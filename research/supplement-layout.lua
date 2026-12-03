-- SPDX-License-Identifier: MIT
-- Keep long headings and formulas legible in the printable and editable tables.
local widths = {
  ["Manuscript"] = {0.20, 0.39, 0.41},
  ["Field and curve"] = {0.26, 0.08, 0.16, 0.14, 0.19, 0.17},
  ["Verification scope"] = {0.72, 0.28},
  ["Curve"] = {0.20, 0.20, 0.16, 0.18, 0.13, 0.13},
  ["Scope"] = {0.77, 0.23},
  ["Puncture"] = {0.18, 0.39, 0.43},
  ["Frobenius permutation of nonzero two-torsion"] = {0.45, 0.09, 0.46},
  ["Moment"] = {0.26, 0.16, 0.58},
  ["Calculation"] = {0.32, 0.68}
}
function Table(t)
  local first = pandoc.utils.stringify(t.head.rows[1].cells[1].contents)
  if widths[first] then
    for i, width in ipairs(widths[first]) do
      t.colspecs[i] = {t.colspecs[i][1], width}
    end
  end
  return t
end

local directory
local github = "https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/blob/main/"

local function location(meta)
  directory = pandoc.utils.stringify(meta["source-directory"])
end

local function repository_link(link)
  if link.target:match("^[%a][%w+.%-]*:") or link.target:match("^[#/]") then
    return link
  end
  local path = directory .. "/" .. link.target
  while path:find("[^/]+/%.%./") do
    path = path:gsub("[^/]+/%.%./", "", 1)
  end
  link.target = github .. path
  return link
end

local function print_figure(image)
  if FORMAT == "latex" then
    local vector = image.src:gsub("%.png$", ".pdf")
    local file = io.open(vector, "rb")
    if file then
      file:close()
      image.src = vector
    end
    image.attributes.width = "98%"
  end
  return image
end

local function reference_heading(heading)
  if FORMAT ~= "latex" or heading.level ~= 1 then return end
  local title = pandoc.utils.stringify(heading.content)
  if title:match("^References") then
    return {heading, pandoc.RawBlock("latex", "\\small")}
  elseif title == "Provenance and reuse" then
    return {pandoc.RawBlock("latex", "\\normalsize"), heading}
  end
end

-- Resolve only actual link/image nodes. Brackets in formulas such as E[2](k)
-- are mathematical notation and are handled entirely by the math writer.
return {{Meta = location},
        {Link = repository_link, Image = print_figure, Header = reference_heading, Table = Table}}
