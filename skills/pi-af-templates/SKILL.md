---
name: pi-af-templates
description: Expert guidance on PI Asset Framework element templates, element inheritance, attribute templates, and template-based queries, based on the official AF SDK documentation. Use when a question depends on which template an element was built from, or when attributes seem missing or inconsistent across similar elements.
---

# Asset Framework templates

## Concepts

- An element can be created from an element template. It then takes its initial categories, attributes, and ports from that template.
- Changes to the template propagate to every element created from it. This is why a template fix can change many elements at once.
- An element that was created from a template, or whose template allows it, can get extra attributes beyond the template.
- Templates can derive from base templates. `GetAllAttributeTemplates` returns the top-level attribute templates for a template and all of its bases.
- `FindElementsByTemplate` returns elements instantiated from a given template. A model element is an `AFModel`, which is a kind of element whose instance type comes from its template.

Sources:
- https://docs.aveva.com/bundle/af-sdk/page/html/T_OSIsoft_AF_Asset_AFElement.htm
- https://docs.aveva.com/bundle/af-sdk/page/html/Methods_T_OSIsoft_AF_Asset_AFElementTemplate.htm

## Creating elements and base templates

- In PI System Explorer, create a template in the Library browser under Element Templates. A template can name a base template to inherit from. Blank names get an incremental suffix.
- Add an attribute template for each property or data item the template should hold.
- Create elements in the Elements browser by choosing New Element and then a template. Most General tab fields are then read-only, because the template controls them.

Sources:
- https://docs.aveva.com/bundle/pi-server-f-af-pse/page/1021818.html
- https://docs.aveva.com/bundle/pi-server-f-af-pse/page/1022497.html

## Using templates with the MCP tools

- `list_element_templates(database_web_id)` lists templates in a database. Use the names with `search_event_frames(template_name=...)`.
- `list_element_categories(database_web_id)` lists categories, which group templates and attributes.
- `get_element_attributes` shows an element's attributes, including those inherited from its template. Compare two elements built from the same template to find local overrides or missing attributes.

## Expert checks

- When two elements from one template disagree, check whether one has extra or overridden attributes before blaming the data.
- If an attribute is missing, check the template's attribute list first. A template change may not have reached the element yet.
- Report the template name with any element-level result. Template-level problems affect every element created from it.
- This server is read-only. Describe template changes for the user to make in PI System Explorer.
