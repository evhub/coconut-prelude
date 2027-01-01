#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0b81d4d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
How the types of Codec.Xlsx are written as XML, and read from it, which mostly
follows from their annotations. In

    data Pane(
        xSplit: float? = None,
        state: PaneState? = None,
        ...
    ) from Part

the fields are attributes with the same names, and a field that isn't a number
or a string, but another Part (or a list of them), is an element inside. What
isn't like that says so:

    bold: T.Annotated[bool?, Value("b")] = None     # <b val="1"/>
    title: T.Annotated[str?, Content("t")] = None   # <t>…</t>
    color: T.Annotated[Color?, Child("fgColor")] = None
    fonts: T.Annotated[Font[], Each("font", inside="fonts")] = NONE

Something that's the same as its field's default isn't written. Elements are
written as strings, and read from those of Python's ElementTree.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import re as _re  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)
from xml.etree import ElementTree as _ET  #26 (line in Coconut source)

from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.types import error  #29 (line in Coconut source)
from prelude.typevars import TypeForm  #30 (line in Coconut source)
from prelude.util import field_defaults  #31 (line in Coconut source)
from prelude.util import field_types  #31 (line in Coconut source)
from prelude.util import type_parts  #31 (line in Coconut source)
from prelude.util import unalias  #31 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    Element = _coconut.TypeAliasType("Element", '_ET.Element')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Element = _coconut_type_alias('Element', '_ET.Element', _coconut.globals())  #33 (line in Coconut source)


#: the default of a field that's a list (one that's read is a list too, so that they're equal)
NONE: T.List[T.Any] = []  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

_OFFICE = "http://schemas.openxmlformats.org/officeDocument/2006/"  #38 (line in Coconut source)
_DRAWING = "http://schemas.openxmlformats.org/drawingml/2006/"  #39 (line in Coconut source)
_PACKAGE = "http://schemas.openxmlformats.org/package/2006/"  #40 (line in Coconut source)

#: what each prefix stands for, in the names that are given to the functions here
NAMESPACES: T.Dict[str, str] = {  #43 (line in Coconut source)
    "": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",  #44 (line in Coconut source)
    "r": _OFFICE + "relationships",  #45 (line in Coconut source)
    "vt": _OFFICE + "docPropsVTypes",  #46 (line in Coconut source)
    "app": _OFFICE + "extended-properties",  #47 (line in Coconut source)
    "custom": _OFFICE + "custom-properties",  #48 (line in Coconut source)
    "a": _DRAWING + "main",  #49 (line in Coconut source)
    "c": _DRAWING + "chart",  #50 (line in Coconut source)
    "xdr": _DRAWING + "spreadsheetDrawing",  #51 (line in Coconut source)
    "rel": _PACKAGE + "relationships",  #52 (line in Coconut source)
    "ct": _PACKAGE + "content-types",  #53 (line in Coconut source)
    "cp": _PACKAGE + "metadata/core-properties",  #54 (line in Coconut source)
    "dc": "http://purl.org/dc/elements/1.1/",  #55 (line in Coconut source)
    "dcterms": "http://purl.org/dc/terms/",  #56 (line in Coconut source)
    "xsi": "http://www.w3.org/2001/XMLSchema-instance",  #57 (line in Coconut source)
    "v": "urn:schemas-microsoft-com:vml",  #58 (line in Coconut source)
    "x": "urn:schemas-microsoft-com:office:excel"}  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


class Invalid(Exception):  #63 (line in Coconut source)
    """Something in a file that isn't what it should be."""  #64 (line in Coconut source)


# Writing:


@_coconut_tco  #70 (line in Coconut source)
def escaped(s: str) -> str:  #70 (line in Coconut source)
    return _coconut_tail_call_of(s.replace("&", "&amp;").replace("<", "&lt;").replace)(">", "&gt;")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escaped)  #70 (line in Coconut source)


_IN_ATTRIBUTES = {  #75 (line in Coconut source)
    ord('"'): "&quot;",  #76 (line in Coconut source)
    ord("\n"): "&#10;",  #77 (line in Coconut source)
    ord("\r"): "&#13;",  #78 (line in Coconut source)
    ord("\t"): "&#9;"}  #79 (line in Coconut source)


def attribute(name: str, x: T.Any) -> str:  #83 (line in Coconut source)
    return (f' {name}="{escaped(to_text(x)).translate(_IN_ATTRIBUTES)}"')  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attribute)  #83 (line in Coconut source)


def tag(name: str, attributes: T.Mapping[str, T.Any], *children: str) -> str:  #88 (line in Coconut source)
    """An element, whose attributes that are None are left out."""  #89 (line in Coconut source)
    _coconut_where_inside_0 = "".join(children)  #91 (line in Coconut source)
    _coconut_where_written_0 = "".join([  #92 (line in Coconut source)
        attribute(key, x) for key, x in attributes.items() if x is not None])  #93 (line in Coconut source)


    return f"<{name}{_coconut_where_written_0}>{_coconut_where_inside_0}</{name}>" if _coconut_where_inside_0 else f"<{name}{_coconut_where_written_0}/>"  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag)  #88 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def value(name: str, x: T.Any) -> str:  #97 (line in Coconut source)
    return _coconut_tail_call_of(tag)(name, {"val": x})  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def listed(name: str, children: _coconut.typing.Sequence[str], counted: bool=False) -> str:  #100 (line in Coconut source)
    """An element with others in it, or nothing if there are none."""  #101 (line in Coconut source)
    if not children:  #102 (line in Coconut source)
        return ""  #102 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #102 (line in Coconut source)
        name, {"count": len(children)} if counted else {}, *children)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def rendered(element: str) -> bytes:  #107 (line in Coconut source)
    """The file whose root is this element."""  #108 (line in Coconut source)
    return _coconut_tail_call_of(('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + element).encode)()  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def document(  #112 (line in Coconut source)
    prefixes: str,  #113 (line in Coconut source)
    name: str,  #114 (line in Coconut source)
    attributes: T.Mapping[str, T.Any],  #115 (line in Coconut source)
    *children: str  #116 (line in Coconut source)
    ) -> bytes:  #117 (line in Coconut source)
    """A whole file, in which the prefixes (with a space between them) are used."""  #118 (line in Coconut source)
    # (names with no prefix are in the first one's namespace, if it's followed by a =)
    _coconut_where_names_0 = {  #121 (line in Coconut source)
        "xmlns" if prefix.endswith("=") else f"xmlns:{prefix}": (  #122 (line in Coconut source)
            NAMESPACES[prefix.rstrip("=")])  #123 (line in Coconut source)
        for prefix in prefixes.split(" ")}  #125 (line in Coconut source)


    # (characters that XML can't have are written by their numbers, as in _x0007_, and so is
    #  a _ that would look like the start of one of those)
    return _coconut_tail_call_of(rendered)(tag(name, {**_coconut_where_names_0, **attributes}, *children))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(document)  #112 (line in Coconut source)


_UNWRITABLE = _re.compile(  #131 (line in Coconut source)
    "_(?=x[0-9A-Fa-f]{4}_)|[\x00-\x08\x0b-\x1f\ufffe\uffff\ud800-\udfff]")  #132 (line in Coconut source)
_BY_NUMBER = _re.compile("_x([0-9A-Fa-f]{4})_")  #134 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def text_element(name: str, s: str) -> str:  #137 (line in Coconut source)
    """An element with some of a cell's text, of which nothing is lost."""  #138 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #139 (line in Coconut source)
        name,  #140 (line in Coconut source)
        {"xml:space": "preserve" if s != s.strip() or "\n" in s else None},  #141 (line in Coconut source)
        escaped(_UNWRITABLE.sub(lambda found: f"_x{ord(found[0]):04X}_", s)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_element)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def text_in(element: Element) -> str:  #146 (line in Coconut source)
    """The text that text_element wrote."""  #147 (line in Coconut source)
    return _coconut_tail_call_of(_BY_NUMBER.sub)(lambda found: chr(int(found[1], 16)), element.text or "")  #148 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_in)  #146 (line in Coconut source)


@memoize(None)  #154 (line in Coconut source)
@_coconut_lazy_annotated  #155 (line in Coconut source)
def qualified(name: str) -> str:  #155 (line in Coconut source)
    """A name as ElementTree has it: qualified("a:blip") is "{http://…/main}blip"."""  #156 (line in Coconut source)
    _coconut_where_prefix_0, _coconut_where___0, _coconut_where_local_0 = name.rpartition(":")  #158 (line in Coconut source)


    return f"{{{NAMESPACES[_coconut_where_prefix_0]}}}{_coconut_where_local_0}"  #157 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def child(element: Element, name: str) -> _coconut.typing.Optional[Element]:  #161 (line in Coconut source)
    return _coconut_tail_call_of(element.find)(qualified(name))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(child)  #161 (line in Coconut source)


def children(element: Element, *names: str) -> T.List[Element]:  #164 (line in Coconut source)
    """The elements that are reached by going through these names."""  #165 (line in Coconut source)
    return reduce(  #166 (line in Coconut source)
        lambda above, name: [x for el in above for x in el.findall(qualified(name))],  #167 (line in Coconut source)
        names,  #168 (line in Coconut source)
        [element,])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(children)  #164 (line in Coconut source)


def is_named(element: Element, name: str) -> bool:  #173 (line in Coconut source)
    return element.tag == qualified(name)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_named)  #173 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def in_element(element: Element, name: str, tp: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #176 (line in Coconut source)
    """An attribute, which has to be there."""  #177 (line in Coconut source)
    _coconut_where_found_0: T.Any = maybe_in_element(element, name, tp)  #179 (line in Coconut source)


    if _coconut_where_found_0 is not None:  #178 (line in Coconut source)
        return _coconut_where_found_0  #178 (line in Coconut source)
    return _coconut_tail_call_of(_missing)(name)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_element)  #176 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def maybe_in_element(  #182 (line in Coconut source)
    element: Element,  #183 (line in Coconut source)
    name: str,  #184 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1]) -> _coconut.typing.Optional[_coconut_typevar_A_1]:  #185 (line in Coconut source)
    """An attribute, if it's there."""  #187 (line in Coconut source)
    _coconut_where_s_0 = element.get(qualified(name) if ":" in name else name)  #189 (line in Coconut source)


    if _coconut_where_s_0 is None:  #188 (line in Coconut source)
        return None  #188 (line in Coconut source)
    return _coconut_tail_call_of(from_text)(tp, _coconut_where_s_0)  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_in_element)  #182 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #192 (line in Coconut source)

def in_element_or(element: Element, name: str, tp: TypeForm[_coconut_typevar_A_2], default: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #192 (line in Coconut source)
    """An attribute, or else the default."""  #193 (line in Coconut source)
    _coconut_where_found_1 = maybe_in_element(element, name, tp)  #195 (line in Coconut source)


    return default if _coconut_where_found_1 is None else _coconut_where_found_1  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_element_or)  #192 (line in Coconut source)


def _missing(name: str) -> T.Any:  #198 (line in Coconut source)
    raise Invalid(f"no {name}")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #198 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #202 (line in Coconut source)

def understood(read: _coconut.typing.Callable[[Element], _coconut_typevar_A_3], elements: _coconut.typing.Iterable[Element]) -> T.List[_coconut_typevar_A_3]:  #202 (line in Coconut source)
    """What's made of the elements, without any that aren't understood."""  #203 (line in Coconut source)

    def one(element: Element) -> T.List[_coconut_typevar_A_3]:  #205 (line in Coconut source)
        try:  #206 (line in Coconut source)
            return [read(element),]  #207 (line in Coconut source)
        except Invalid:  #208 (line in Coconut source)
            return []  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"Element": lambda: Element, "T": lambda: T, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #205 (line in Coconut source)


    return [x for element in elements for x in one(element)]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(understood)  #202 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def read_as(tp: T.Any) -> (_coconut.typing.Callable[[Element], T.Any]):  #214 (line in Coconut source)
    return _coconut_tail_call_of(method)(tp, "__fromXML__")  #214 (line in Coconut source)


# Text in attributes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_as)  #214 (line in Coconut source)


class Codes():  #220 (line in Coconut source)
    """What the strings of a T.Literal type are in a file, if it's something else."""  #221 (line in Coconut source)

    def __init__(self, codes: T.Dict[str, str]) -> None:  #223 (line in Coconut source)
        self.codes = codes  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #224 (line in Coconut source)

def codes_of(tp: T.Any) -> T.Dict[str, str]:  #227 (line in Coconut source)
    """The codes of a type that has them."""  #228 (line in Coconut source)
    return unalias(tp, True).__metadata__[0].codes  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codes_of)  #227 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #232 (line in Coconut source)

def code_in(codes: T.Mapping[str, _coconut_typevar_A_4], name: str) -> _coconut_typevar_A_4:  #232 (line in Coconut source)
    """What something with this name is written as."""  #233 (line in Coconut source)
    if name not in codes:  #234 (line in Coconut source)
        error(f"{name!r} isn't one of {', '.join(codes)}")  #235 (line in Coconut source)
    return codes[name]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(code_in)  #232 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    def to_text(x: T.Any) -> str:  #239 (line in Coconut source)

        if _coconut.isinstance(x, str):  #241 (line in Coconut source)
            _coconut_case_x_0 = x  #241 (line in Coconut source)
            return _coconut_case_x_0  #241 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #242 (line in Coconut source)
            _coconut_case_x_1 = x  #242 (line in Coconut source)
            return "1" if _coconut_case_x_1 else "0"  #242 (line in Coconut source)
        if _coconut.isinstance(x, float):  #243 (line in Coconut source)
            _coconut_case_x_2 = x  #244 (line in Coconut source)
            return (str(int(_coconut_case_x_2)) if _coconut_case_x_2.is_integer() and abs(_coconut_case_x_2) < 1e15 else repr(_coconut_case_x_2))  #244 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #246 (line in Coconut source)
            _coconut_case_x_3 = x  #246 (line in Coconut source)
            return " ".join(_coconut_case_x_3)  #246 (line in Coconut source)
        return str(x)  #247 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #239 (line in Coconut source)
    def to_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_0:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #241 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #241 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_0 = True  #241 (line in Coconut source)
            if _coconut_match_check_0:  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  #241 (line in Coconut source)

                return x  #241 (line in Coconut source)

        if not _coconut_match_check_0:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, bool):  #242 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_0 = True  #242 (line in Coconut source)
            if _coconut_match_check_0:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)

                return "1" if x else "0"  #242 (line in Coconut source)

        if not _coconut_match_check_0:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, float):  #243 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_0 = True  #243 (line in Coconut source)
            if _coconut_match_check_0:  #243 (line in Coconut source)
                x = _coconut_match_set_name_x  #243 (line in Coconut source)

                return (str(int(x)) if x.is_integer() and abs(x) < 1e15 else repr(x))  #244 (line in Coconut source)

        if not _coconut_match_check_0:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #246 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, tuple):  #246 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_0 = True  #246 (line in Coconut source)
            if _coconut_match_check_0:  #246 (line in Coconut source)
                x = _coconut_match_set_name_x  #246 (line in Coconut source)

                return " ".join(x)  #246 (line in Coconut source)

        if not _coconut_match_check_0:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_0 = True  #247 (line in Coconut source)
            if _coconut_match_check_0:  #247 (line in Coconut source)
                x = _coconut_match_set_name_x  #247 (line in Coconut source)

                return str(x)  #247 (line in Coconut source)



        if _coconut_match_check_0 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def to_text', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




_BOOLS = {"1": True, "true": True, "on": True, "0": False, "false": False, "off": False}  #250 (line in Coconut source)


def _looked_up(what: str, table: T.Mapping[str, T.Any], s: str) -> T.Any:  #253 (line in Coconut source)
    found = table.get(s)  #254 (line in Coconut source)
    if found is None:  #255 (line in Coconut source)
        raise Invalid(f"{s!r} isn't {what}")  #256 (line in Coconut source)
    return found  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #253 (line in Coconut source)


def _number(tp: type, s: str) -> T.Any:  #260 (line in Coconut source)
    try:  #261 (line in Coconut source)
        return tp(s)  #262 (line in Coconut source)
    except ValueError as err:  #263 (line in Coconut source)
        raise Invalid(f"{s!r} isn't a number") from err  #264 (line in Coconut source)


# (each type has a function from its text, and maybe one to it)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #260 (line in Coconut source)


@memoize(None)  #268 (line in Coconut source)
@_coconut_tco  #269 (line in Coconut source)
@_coconut_lazy_annotated  #269 (line in Coconut source)
def _text_codec(tp: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[str], T.Any], (_coconut.typing.Callable[[T.Any], str])]):  #269 (line in Coconut source)
    origin, args = type_parts(tp)  #270 (line in Coconut source)
    if (hasattr)(unalias(tp, True), "__metadata__"):  #271 (line in Coconut source)
        codes = codes_of(tp)  #272 (line in Coconut source)
        names = {code: name for name, code in codes.items()}  #273 (line in Coconut source)
        return _coconut_partial(_looked_up, f"one of {', '.join(names)}", names), _coconut_partial(code_in, codes)  #274 (line in Coconut source)
    if origin is T.Union:  #275 (line in Coconut source)
        return _coconut_tail_call_of(_text_codec)(next((arg for arg in args if arg is not type(None))))  #276 (line in Coconut source)
    if origin is T.Literal:  #277 (line in Coconut source)
        return (  #278 (line in Coconut source)
            _coconut_partial(_looked_up, f"one of {', '.join(args)}", {arg: arg for arg in args}), ident)  #279 (line in Coconut source)
    if origin is bool:  #281 (line in Coconut source)
        return _coconut_partial(_looked_up, "true or false", _BOOLS), to_text  #282 (line in Coconut source)
    if origin in (int, float):  #283 (line in Coconut source)
        return _coconut_partial(_number, origin), to_text  #284 (line in Coconut source)
    if origin is tuple:  #285 (line in Coconut source)
        return (lambda s: tuple(s.split())), to_text  #286 (line in Coconut source)
    if origin is str:  #287 (line in Coconut source)
        return ident, ident  #288 (line in Coconut source)
    return method(origin, "__fromText__"), ((lambda _coconut_obj: _coconut_obj.__toText__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__toText__"))  #289 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def from_text(tp: TypeForm[_coconut_typevar_A_5], s: str) -> _coconut_typevar_A_5:  #292 (line in Coconut source)
    return _coconut_tail_call_of(_text_codec(tp)[0])(s)  #292 (line in Coconut source)


# Parts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_text)  #292 (line in Coconut source)


class Attribute(_coconut.NamedTuple("Attribute", [("name", 'str'), ("always", 'bool')])):  #298 (line in Coconut source)
    """A field that's an attribute, and whether it's written if it's the default."""  #299 (line in Coconut source)


    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('name', 'always')  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        name: str  #298 (line in Coconut source)
        always: bool  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, always,) = _coconut.data_field_getters(2)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)
    def __new__(cls, name: str="", always: bool=False):  #298 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, always))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #298 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "always": __new__.__defaults__[1]}  #298 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'always'))  #298 (line in Coconut source)

class Value(_coconut.NamedTuple("Value", [("name", 'str'), ("missing", 'T.Any')])):  #302 (line in Coconut source)
    """A field that's in an element's attribute val, and what it is if that's not there."""  #303 (line in Coconut source)


    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('name', 'missing')  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        name: str  #302 (line in Coconut source)
        missing: T.Any  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, missing,) = _coconut.data_field_getters(2)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    def __new__(cls, name: str="", missing: T.Any=None):  #302 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, missing))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #302 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "missing": __new__.__defaults__[1]}  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'missing'))  #302 (line in Coconut source)

class Content(_coconut.NamedTuple("Content", [("name", 'str')])):  #306 (line in Coconut source)
    """A field that's the text in an element, or in one inside of others ("c:tx/c:f")."""  #307 (line in Coconut source)


    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ('name',)  #306 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        name: str  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)
    def __new__(cls, name: str=""):  #306 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name,))  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #306 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0]}  #306 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #306 (line in Coconut source)

class Child(_coconut.NamedTuple("Child", [("name", 'str')])):  #310 (line in Coconut source)
    """A field that's a Part, in an element with another name."""  #311 (line in Coconut source)


    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('name',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        name: str  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    def __new__(cls, name: str=""):  #310 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name,))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #310 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0]}  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #310 (line in Coconut source)

class Each(_coconut.NamedTuple("Each", [("name", 'str'), ("inside", '_coconut.typing.Optional[str]'), ("counted", 'bool'), ("numbered", '_coconut.typing.Sequence[str]')])):  #314 (line in Coconut source)
    """
    A list of Parts, which might all be inside of another element. Each starts
    with an element for each of the names in numbered, which say its position.
    """  #323 (line in Coconut source)


    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('name', 'inside', 'counted', 'numbered')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        name: str  #314 (line in Coconut source)
        inside: _coconut.typing.Optional[str]  #314 (line in Coconut source)
        counted: bool  #314 (line in Coconut source)
        numbered: _coconut.typing.Sequence[str]  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, inside, counted, numbered,) = _coconut.data_field_getters(4)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    def __new__(cls,  #314 (line in Coconut source)
        name: str="",  #315 (line in Coconut source)
        inside: _coconut.typing.Optional[str]=None,  #316 (line in Coconut source)
        counted: bool=False,  #317 (line in Coconut source)
        numbered: _coconut.typing.Sequence[str]=()):  #318 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, inside, counted, numbered))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #314 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "inside": __new__.__defaults__[1], "counted": __new__.__defaults__[2], "numbered": __new__.__defaults__[3]}  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'inside', 'counted', 'numbered'))  #314 (line in Coconut source)

if TYPE_CHECKING:  #326 (line in Coconut source)
    _How = _coconut.TypeAliasType("_How", '_coconut.typing.Union[Attribute, Value, Content, Child, Each]')  # type: _coconut.typing.TypeAlias  #326 (line in Coconut source)
else:  #326 (line in Coconut source)
    _How = _coconut_type_alias('_How', '_coconut.typing.Union[Attribute, Value, Content, Child, Each]', _coconut.globals())  #326 (line in Coconut source)



class _Field(_coconut.NamedTuple("_Field", [("name", 'str'), ("how", '_How'), ("tp", 'T.Any'), ("default", 'T.Any'), ("is_needed", 'bool')])):  #329 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('name', 'how', 'tp', 'default', 'is_needed')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        name: str  #329 (line in Coconut source)
        how: _How  #329 (line in Coconut source)
        tp: T.Any  #329 (line in Coconut source)
        default: T.Any  #329 (line in Coconut source)
        is_needed: bool  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, how, tp, default, is_needed,) = _coconut.data_field_getters(5)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'how', 'tp', 'default', 'is_needed'))  #329 (line in Coconut source)


def _without_none(tp: T.Any) -> T.Any:  #332 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #334 (line in Coconut source)
    _coconut_where_others_0 = [arg for arg in _coconut_where_args_0 if arg is not type(None)]  #335 (line in Coconut source)


    return _coconut_where_others_0[0] if _coconut_where_origin_0 is T.Union and len(_coconut_where_others_0) == 1 else tp  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_none)  #332 (line in Coconut source)


def _field(  #338 (line in Coconut source)
    name: str,  #339 (line in Coconut source)
    hint: T.Any,  #340 (line in Coconut source)
    defaults: T.Mapping[str, T.Any],  #341 (line in Coconut source)
    prefix: str  #342 (line in Coconut source)
    ) -> _Field:  #343 (line in Coconut source)
    """What's known of a field from its annotation."""  #344 (line in Coconut source)
    given: T.Any = [  #345 (line in Coconut source)
        x for x in getattr(hint, "__metadata__", ())  #346 (line in Coconut source)
        if (_coconut.isinstance)(x, (Attribute, Value, Content, Child, Each))]  #347 (line in Coconut source)
    plain = _without_none(T.get_args(hint)[0] if given else hint)  #349 (line in Coconut source)
    origin, args = type_parts(plain)  #350 (line in Coconut source)
    is_list = (_coconut.isinstance)(origin, type) and issubclass(origin, T.Sequence) and (  #351 (line in Coconut source)
        not _coconut.issubclass(origin, (str, tuple)))  #352 (line in Coconut source)
    inner = args[0] if is_list else plain  #354 (line in Coconut source)
    how: T.Any = (  #355 (line in Coconut source)
        given[0] if given  #356 (line in Coconut source)
        else Each() if is_list  #357 (line in Coconut source)
        else Child() if (defines)(type_parts(inner)[0], "__toXML__")  #358 (line in Coconut source)
        else Attribute())  #359 (line in Coconut source)
    named = how if how.name else how._replace(  #361 (line in Coconut source)
        name=name if (_coconut.isinstance)(how, Attribute) else prefix + name)  #362 (line in Coconut source)
    return _Field(name, named, inner, defaults.get(name), name not in defaults)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #338 (line in Coconut source)


@memoize(None)  #367 (line in Coconut source)
@_coconut_lazy_annotated  #368 (line in Coconut source)
def _fields(cls: T.Any) -> T.List[_Field]:  #368 (line in Coconut source)
    return [  #369 (line in Coconut source)
        _field(name, hint, field_defaults(cls), cls._prefix)  #370 (line in Coconut source)
        for name, hint in field_types(cls, annotated=True).items()]  #371 (line in Coconut source)



def _attributes_of(part: T.Any, field: _Field) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]:  #375 (line in Coconut source)
    """A field's attribute, if it is one."""  #376 (line in Coconut source)
    x = getattr(part, field.name)  #377 (line in Coconut source)
    if (  #378 (line in Coconut source)
        not (_coconut.isinstance)(field.how, Attribute)  #379 (line in Coconut source)
        or x is None  #380 (line in Coconut source)
        or x == field.default and not field.how.always and not field.is_needed):  #381 (line in Coconut source)
        return []  #383 (line in Coconut source)
    return [(field.how.name, _text_codec(field.tp)[1](x)),]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_of)  #375 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    def _element_of(how: _How, x: T.Any, tp: T.Any) -> str:  #387 (line in Coconut source)
        """A field's element, if it is one."""  #387 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #387 (line in Coconut source)
            if _coconut.isinstance(how, Attribute) or _coconut.isinstance(how, Value) or _coconut.isinstance(how, Content) or _coconut.isinstance(how, Child) or _coconut.isinstance(how, Each):  #387 (line in Coconut source)
                pass  #387 (line in Coconut source)
            else:  #387 (line in Coconut source)
                _coconut.match_unhandled(how)  #387 (line in Coconut source)
                if x is None:  #387 (line in Coconut source)
                    pass  #387 (line in Coconut source)
                else:  #387 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #387 (line in Coconut source)
        if _coconut.isinstance(how, Attribute):  #390 (line in Coconut source)
            return ""  #390 (line in Coconut source)
        if x is None:  #391 (line in Coconut source)
            return ""  #391 (line in Coconut source)
        if _coconut.isinstance(how, Value):  #392 (line in Coconut source)
            _coconut_case_name_0 = how.name  #392 (line in Coconut source)
            return value(_coconut_case_name_0, _text_codec(tp)[1](x))  #392 (line in Coconut source)
        if _coconut.isinstance(how, Content):  #393 (line in Coconut source)
            _coconut_case_name_1 = how.name  #393 (line in Coconut source)
            return reduce(  #393 (line in Coconut source)
                lambda inner, outer: tag(outer, {}, inner),  #394 (line in Coconut source)
                reversed(_coconut_case_name_1.split("/")),  #395 (line in Coconut source)
                escaped(_text_codec(tp)[1](x)))  #396 (line in Coconut source)
        if _coconut.isinstance(how, Child):  #398 (line in Coconut source)
            _coconut_case_name_2 = how.name  #398 (line in Coconut source)
            return method(x, "__toXML__")(_coconut_case_name_2)  #398 (line in Coconut source)
        if _coconut.isinstance(how, Each) and _coconut.isinstance(how.numbered, _coconut.abc.Sequence) and not _coconut.isinstance(how.numbered, (_coconut.str, _coconut.bytes)) and _coconut.len(how.numbered) == 0 and _coconut.bool():  #399 (line in Coconut source)
            _coconut_case_name_3 = how.name  #399 (line in Coconut source)
            inside = how.inside  #399 (line in Coconut source)
            counted = how.counted  #399 (line in Coconut source)
            _coconut_case_xs_0 = x  #399 (line in Coconut source)
            _coconut_where_elements_0 = [method(x, "__toXML__")(_coconut_case_name_3) for x in _coconut_case_xs_0]  #401 (line in Coconut source)
            return "".join(_coconut_where_elements_0) if inside is None else listed(inside, _coconut_where_elements_0, counted)  #400 (line in Coconut source)

        if _coconut.isinstance(how, Each):  #402 (line in Coconut source)
            _coconut_case_name_4 = how.name  #402 (line in Coconut source)
            numbered = how.numbered  #402 (line in Coconut source)
            _coconut_case_xs_1 = x  #402 (line in Coconut source)
            return "".join([  #402 (line in Coconut source)
                x.__toXML__(_coconut_case_name_4, before="".join([value(number, i) for number in numbered]))  #403 (line in Coconut source)
                for i, x in enumerate(_coconut_case_xs_1)])  #404 (line in Coconut source)


        raise _coconut.NotImplementedError  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    @_coconut_match_params('1 how, x, tp', {"how": '_How', "x": 'T.Any', "tp": 'T.Any', "return": 'str'})  #387 (line in Coconut source)
    def _element_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #387 (line in Coconut source)
        """A field's element, if it is one."""  #387 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #387 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #387 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #387 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #387 (line in Coconut source)
        if not _coconut_match_check_1:  #390 (line in Coconut source)
            if _coconut_match_args_len == 3:  #390 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Attribute):  #390 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Attribute and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Attribute, 'Attribute', 2)  #390 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_1 = True  #390 (line in Coconut source)
            if _coconut_match_check_1:  #390 (line in Coconut source)

                return ""  #390 (line in Coconut source)

        if not _coconut_match_check_1:  #391 (line in Coconut source)
            if _coconut_match_args_len == 3:  #391 (line in Coconut source)
                if _coconut_match_args[1] is None:  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)

                return ""  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #392 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #392 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Value):  #392 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Value and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, Value, 'Value', 2)  #392 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #392 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_9  #392 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #392 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                name = _coconut_match_set_name_name  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #392 (line in Coconut source)

                return _coconut_tail_call_of(value)(name, _text_codec(tp)[1](x))  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Content):  #393 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Content and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Content, 'Content', 1)  #393 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #393 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13  #393 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                name = _coconut_match_set_name_name  #393 (line in Coconut source)
                x = _coconut_match_set_name_x  #393 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #393 (line in Coconut source)

                return reduce(  #393 (line in Coconut source)
                    lambda inner, outer: tag(outer, {}, inner),  #394 (line in Coconut source)
                    reversed(name.split("/")),  #395 (line in Coconut source)
                    escaped(_text_codec(tp)[1](x)))  #396 (line in Coconut source)

        if not _coconut_match_check_1:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Child):  #398 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Child and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Child, 'Child', 1)  #398 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_1 = True  #398 (line in Coconut source)
            if _coconut_match_check_1:  #398 (line in Coconut source)
                name = _coconut_match_set_name_name  #398 (line in Coconut source)
                x = _coconut_match_set_name_x  #398 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__toXML__"))(name)  #398 (line in Coconut source)

        if not _coconut_match_check_1:  #399 (line in Coconut source)
            if not TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Each)) if _coconut_match_args_len == 3 else False  #399 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #399 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #399 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #399 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #399 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[1]  #399 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Each)):  #399 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Each and _coconut.len(_coconut_match_temp_17) == 4 else _coconut_match_data_fields(_coconut_match_temp_17, Each, 'Each', 4)  #399 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #399 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_18[0]  #399 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_18[1]  #399 (line in Coconut source)
                            _coconut_match_set_name_counted = _coconut_match_temp_18[2]  #399 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[3]  #399 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 0):  #399 (line in Coconut source)
                                if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                    _coconut_match_check_1 = True  #399 (line in Coconut source)
                if _coconut_match_check_1:  #399 (line in Coconut source)
                    name = _coconut_match_set_name_name  #399 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #399 (line in Coconut source)
                    counted = _coconut_match_set_name_counted  #399 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #399 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #399 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Each(name, inside, counted, ()), xs, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                    _coconut_where_elements_0 = [method(x, "__toXML__")(name) for x in xs]  #401 (line in Coconut source)
                    if inside is None:  #400 (line in Coconut source)
                        return "".join(_coconut_where_elements_0)  #400 (line in Coconut source)
                    return _coconut_tail_call_of(listed)(inside, _coconut_where_elements_0, counted)  #400 (line in Coconut source)


        if not _coconut_match_check_1:  #402 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #402 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #402 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[1]  #402 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, Each)):  #402 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Each and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, Each, 'Each', 4)  #402 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #402 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_21[0]  #402 (line in Coconut source)
                            _coconut_match_set_name_numbered = _coconut_match_temp_21[3]  #402 (line in Coconut source)
                            if not _coconut_match_kwargs:  #402 (line in Coconut source)
                                _coconut_match_check_1 = True  #402 (line in Coconut source)
                if _coconut_match_check_1:  #402 (line in Coconut source)
                    name = _coconut_match_set_name_name  #402 (line in Coconut source)
                    numbered = _coconut_match_set_name_numbered  #402 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #402 (line in Coconut source)

                    return "".join([  #402 (line in Coconut source)
                        x.__toXML__(name, before="".join([value(number, i) for number in numbered]))  #403 (line in Coconut source)
                        for i, x in enumerate(xs)])  #404 (line in Coconut source)



        if _coconut_match_check_1 is False:  #387 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element_of', _coconut_match_args, _coconut_match_kwargs)  #387 (line in Coconut source)




if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _read_field(how: _How, element: Element, tp: T.Any) -> T.Any:  #408 (line in Coconut source)
        """A field's value, or None if it isn't there."""  #408 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #408 (line in Coconut source)
            if _coconut.isinstance(how, Attribute) or _coconut.isinstance(how, Value) or _coconut.isinstance(how, Content) or _coconut.isinstance(how, Child) or _coconut.isinstance(how, Each):  #408 (line in Coconut source)
                pass  #408 (line in Coconut source)
            else:  #408 (line in Coconut source)
                _coconut.match_must_be_total(how)  #408 (line in Coconut source)
        if _coconut.isinstance(how, Attribute):  #411 (line in Coconut source)
            _coconut_case_name_5 = how.name  #411 (line in Coconut source)
            return maybe_in_element(element, _coconut_case_name_5, tp)  #411 (line in Coconut source)
        if _coconut.isinstance(how, Value):  #412 (line in Coconut source)
            _coconut_case_name_6 = how.name  #412 (line in Coconut source)
            missing = how.missing  #412 (line in Coconut source)
            _coconut_where_inside_1 = child(element, _coconut_case_name_6)  #416 (line in Coconut source)
            return None if _coconut_where_inside_1 is None else in_element_or(  #413 (line in Coconut source)
                _coconut_where_inside_1, "val", tp, True if tp is bool else missing)  #414 (line in Coconut source)

        if _coconut.isinstance(how, Content):  #417 (line in Coconut source)
            _coconut_case_name_7 = how.name  #417 (line in Coconut source)
            _coconut_where_found_2 = children(element, *_coconut_case_name_7.split("/"))  #419 (line in Coconut source)
            return from_text(tp, _coconut_where_found_2[0].text or "") if _coconut_where_found_2 else None  #418 (line in Coconut source)

        if _coconut.isinstance(how, Child):  #420 (line in Coconut source)
            _coconut_case_name_8 = how.name  #420 (line in Coconut source)
            _coconut_where_inside_2 = child(element, _coconut_case_name_8)  #422 (line in Coconut source)
            return None if _coconut_where_inside_2 is None else read_as(tp)(_coconut_where_inside_2)  #421 (line in Coconut source)

        if _coconut.isinstance(how, Each):  #423 (line in Coconut source)
            _coconut_case_name_9 = how.name  #423 (line in Coconut source)
            inside = how.inside  #423 (line in Coconut source)
            return understood(  #423 (line in Coconut source)
                read_as(tp), children(element, *([] if inside is None else [inside,]), _coconut_case_name_9))  #424 (line in Coconut source)


        raise _coconut.NotImplementedError  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 how, element, tp', {"how": '_How', "element": 'Element', "tp": 'T.Any', "return": 'T.Any'})  #408 (line in Coconut source)
    def _read_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """A field's value, or None if it isn't there."""  #408 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_2:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("element" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #411 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("element")  #411 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Attribute):  #411 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Attribute and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Attribute, 'Attribute', 2)  #411 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_23  #411 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_24  #411 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_2 = True  #411 (line in Coconut source)
            if _coconut_match_check_2:  #411 (line in Coconut source)
                name = _coconut_match_set_name_name  #411 (line in Coconut source)
                element = _coconut_match_set_name_element  #411 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #411 (line in Coconut source)

                return _coconut_tail_call_of(maybe_in_element)(element, name, tp)  #411 (line in Coconut source)

        if not _coconut_match_check_2:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("element" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("element")  #412 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Value):  #412 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Value and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Value, 'Value', 2)  #412 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_27  #412 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_28  #412 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #412 (line in Coconut source)
                        _coconut_match_set_name_missing = _coconut_match_temp_29[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_2 = True  #412 (line in Coconut source)
            if _coconut_match_check_2:  #412 (line in Coconut source)
                name = _coconut_match_set_name_name  #412 (line in Coconut source)
                missing = _coconut_match_set_name_missing  #412 (line in Coconut source)
                element = _coconut_match_set_name_element  #412 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #412 (line in Coconut source)

                _coconut_where_inside_1 = child(element, name)  #416 (line in Coconut source)
                if _coconut_where_inside_1 is None:  #413 (line in Coconut source)
                    return None  #413 (line in Coconut source)
                return _coconut_tail_call_of(in_element_or)(  #413 (line in Coconut source)
                    _coconut_where_inside_1, "val", tp, True if tp is bool else missing)  #414 (line in Coconut source)


        if not _coconut_match_check_2:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("element" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #417 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("element")  #417 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Content):  #417 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Content and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Content, 'Content', 1)  #417 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_31  #417 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_32  #417 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #417 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_33[0]  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_2 = True  #417 (line in Coconut source)
            if _coconut_match_check_2:  #417 (line in Coconut source)
                name = _coconut_match_set_name_name  #417 (line in Coconut source)
                element = _coconut_match_set_name_element  #417 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #417 (line in Coconut source)

                _coconut_where_found_2 = children(element, *name.split("/"))  #419 (line in Coconut source)
                if _coconut_where_found_2:  #418 (line in Coconut source)
                    return _coconut_tail_call_of(from_text)(tp, _coconut_where_found_2[0].text or "")  #418 (line in Coconut source)
                return None  #418 (line in Coconut source)


        if not _coconut_match_check_2:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #420 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("element" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("element")  #420 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Child):  #420 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Child and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, Child, 'Child', 1)  #420 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_35  #420 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_36  #420 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_37[0]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_2 = True  #420 (line in Coconut source)
            if _coconut_match_check_2:  #420 (line in Coconut source)
                name = _coconut_match_set_name_name  #420 (line in Coconut source)
                element = _coconut_match_set_name_element  #420 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #420 (line in Coconut source)

                _coconut_where_inside_2 = child(element, name)  #422 (line in Coconut source)
                if _coconut_where_inside_2 is None:  #421 (line in Coconut source)
                    return None  #421 (line in Coconut source)
                return _coconut_tail_call_of(read_as(tp))(_coconut_where_inside_2)  #421 (line in Coconut source)


        if not _coconut_match_check_2:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("element" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("element")  #423 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Each):  #423 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Each and _coconut.len(_coconut_match_temp_38) == 4 else _coconut_match_data_fields(_coconut_match_temp_38, Each, 'Each', 4)  #423 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_39  #423 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_40  #423 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #423 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #423 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_41[1]  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_2 = True  #423 (line in Coconut source)
            if _coconut_match_check_2:  #423 (line in Coconut source)
                name = _coconut_match_set_name_name  #423 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #423 (line in Coconut source)
                element = _coconut_match_set_name_element  #423 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #423 (line in Coconut source)

                return _coconut_tail_call_of(understood)(  #423 (line in Coconut source)
                    read_as(tp), children(element, *([] if inside is None else [inside,]), name))  #424 (line in Coconut source)



        if _coconut_match_check_2 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_field', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)




class Part():  #428 (line in Coconut source)
    """
    A type that's an element, whose fields are its attributes and what's in it,
    in their order. The names of those elements start with _prefix.
    """  #432 (line in Coconut source)
    _prefix: T.ClassVar[str] = ""  #433 (line in Coconut source)

    @_coconut_tco  #435 (line in Coconut source)
    def __toXML__(  #435 (line in Coconut source)
        self,  #436 (line in Coconut source)
        name: str,  #437 (line in Coconut source)
        attributes: T.Mapping[str, T.Any]=frozendict(),  #438 (line in Coconut source)
        before: str="",  #439 (line in Coconut source)
        after: str=""  #440 (line in Coconut source)
        ) -> str:  #441 (line in Coconut source)
        """It as an element, with anything else that belongs in it."""  #442 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #443 (line in Coconut source)
            name, {**attributes, **attributes_of(self)}, before, elements_of(self), after)  #444 (line in Coconut source)


    @classmethod  #447 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> T.Any:  #448 (line in Coconut source)
        return _coconut_tail_call_of(cls)(**fields_in(cls, element))  #448 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #448 (line in Coconut source)

def attributes_of(part: Part) -> T.Dict[str, str]:  #451 (line in Coconut source)
    """Those of a part's fields that are attributes."""  #452 (line in Coconut source)
    return dict([x for field in _fields(type(part)) for x in _attributes_of(part, field)])  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributes_of)  #451 (line in Coconut source)


def elements_of(part: Part, names: _coconut.typing.Optional[_coconut.typing.Iterable[str]]=None) -> str:  #456 (line in Coconut source)
    """A part's fields that are elements (or those of them with these names)."""  #457 (line in Coconut source)
    return "".join([  #458 (line in Coconut source)
        _element_of(field.how, getattr(part, field.name), field.tp)  #459 (line in Coconut source)
        for field in _fields(type(part))  #460 (line in Coconut source)
        if names is None or field.name in names])  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements_of)  #456 (line in Coconut source)


def fields_in(  #465 (line in Coconut source)
    cls: T.Any,  #466 (line in Coconut source)
    element: Element,  #467 (line in Coconut source)
    attributes: _coconut.typing.Optional[Element]=None  #468 (line in Coconut source)
    ) -> T.Dict[str, T.Any]:  #469 (line in Coconut source)
    """A part's fields, whose attributes may be another element's."""  #470 (line in Coconut source)
    _coconut_where_outside_0 = element if attributes is None else attributes  #472 (line in Coconut source)

    @_coconut_tco  #474 (line in Coconut source)
    def _coconut_where_read_0(field: _Field) -> T.Any:  #474 (line in Coconut source)
        is_outside = (_coconut.isinstance)(field.how, Attribute)  #475 (line in Coconut source)
        found = _read_field(field.how, _coconut_where_outside_0 if is_outside else element, field.tp)  #476 (line in Coconut source)
        if found is not None:  #478 (line in Coconut source)
            return found  #478 (line in Coconut source)
        if not field.is_needed:  #479 (line in Coconut source)
            return field.default  #479 (line in Coconut source)
        return _coconut_tail_call_of(_missing)(field.how.name)  #480 (line in Coconut source)


    # Relationships between files:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_read_0, None, lambda: {"_Field": lambda: _Field, "T": lambda: T})  #474 (line in Coconut source)


    return {field.name: _coconut_where_read_0(field) for field in _fields(cls)}  #471 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fields_in)  #465 (line in Coconut source)


def relation_type(name: str) -> str:  #487 (line in Coconut source)
    return NAMESPACES["r"] + "/" + name  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relation_type)  #487 (line in Coconut source)


__all__ = [  #490 (line in Coconut source)
    "Element",  #491 (line in Coconut source)
    "NONE",  #492 (line in Coconut source)
    "NAMESPACES",  #493 (line in Coconut source)
    "Invalid",  #494 (line in Coconut source)
    "escaped",  #495 (line in Coconut source)
    "attribute",  #496 (line in Coconut source)
    "tag",  #497 (line in Coconut source)
    "value",  #498 (line in Coconut source)
    "listed",  #499 (line in Coconut source)
    "rendered",  #500 (line in Coconut source)
    "document",  #501 (line in Coconut source)
    "text_element",  #502 (line in Coconut source)
    "text_in",  #503 (line in Coconut source)
    "qualified",  #504 (line in Coconut source)
    "child",  #505 (line in Coconut source)
    "children",  #506 (line in Coconut source)
    "is_named",  #507 (line in Coconut source)
    "in_element",  #508 (line in Coconut source)
    "maybe_in_element",  #509 (line in Coconut source)
    "in_element_or",  #510 (line in Coconut source)
    "understood",  #511 (line in Coconut source)
    "read_as",  #512 (line in Coconut source)
    "Codes",  #513 (line in Coconut source)
    "codes_of",  #514 (line in Coconut source)
    "code_in",  #515 (line in Coconut source)
    "to_text",  #516 (line in Coconut source)
    "from_text",  #517 (line in Coconut source)
    "Attribute",  #518 (line in Coconut source)
    "Value",  #519 (line in Coconut source)
    "Content",  #520 (line in Coconut source)
    "Child",  #521 (line in Coconut source)
    "Each",  #522 (line in Coconut source)
    "Part",  #523 (line in Coconut source)
    "attributes_of",  #524 (line in Coconut source)
    "elements_of",  #525 (line in Coconut source)
    "fields_in",  #526 (line in Coconut source)
    "relation_type"]  #527 (line in Coconut source)
