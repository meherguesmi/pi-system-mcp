---
name: pi-af-data-references
description: Expert guidance on PI Asset Framework (AF) attribute data references and their configuration strings, from the official PI Server AF documentation. Use when an AF attribute returns no value, returns the wrong units or time basis, or needs a point created from an attribute template.
---

# AF data references and configuration strings

## Concepts

- An AF attribute can get its value from a PI point through a PI point data reference. The attribute's configuration string holds the point path and optional parameters.
- The minimum configuration string is the point path, for example `\\MyPIDataArchiveServer\sinusoid`.
- Parameters follow the path and are separated by semicolons (`;`). Examples from the official docs:
  - `TimeMethod=ExactTime` returns the value at the exact time requested.
  - `UOM=°C` returns the value in a unit of measure.
  - `TimeMethod=NotSupported;TimeRangeMethod=Total;RateConversion=day` returns a total over a time range.
- An attribute template can use substitution tokens, such as `\\%Server%\%Element%.%Attribute%`. Each element then resolves its own point.
- A template can also ask AF to create the point. Creation parameters include `ptclassname`, `pointtype`, `engunits`, `location1` to `location5`, and `pointsource`.

Source: https://docs.aveva.com/bundle/pi-server-f-af-pse/page/1018613.html

## Creating points from a template

- The attribute template must use the Tag Creation option for its PI point data reference.
- Tag name can use substitution parameters, so AF builds a unique name for each element's point.
- Set the point class and point type in Tag Creation Settings. You can import attribute values from an existing point.
- Right-click the attribute and choose Create or Update Data Reference. This works for elements that were created from the template.
- After creation, values may show as `Pt. Created` until the interface writes them to the Data Archive.

Source: https://docs.aveva.com/bundle/pi-server-f-af-pse/page/1022659.html

## Diagnosing a missing or wrong value

- Check the configuration string first. A wrong path or a missing server name is the most common cause. Compare it with the point you expect.
- If the value is in the wrong units, check `UOM` in the string and the point's engineering units.
- If a total or rate looks wrong, check `TimeRangeMethod` and `RateConversion`. A total is not the same as an average.
- Substitution tokens resolve per element. If one element is wrong, check that element's name and its attribute values.

## Using this with the MCP tools

- `get_attribute` shows an attribute's configuration and its data reference, if the server returns it.
- `get_attribute_value` returns the value the attribute resolves to now. Compare it with `get_point_value` for the referenced point.
- This server is read-only. Describe configuration-string changes for the user to make in PI System Explorer.
