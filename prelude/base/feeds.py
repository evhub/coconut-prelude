#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x569f37f9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/base/feeds.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What the modules of the feed package (Text.Atom, Text.RSS, Text.RSS1, and Text.Feed)
share: finding things in Data.XML.Types' elements, and making and rendering them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #9 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #9 (line in Coconut source)
from prelude.Data.Text.Read import decimal  #10 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #11 (line in Coconut source)
from prelude.Data.XML.Types import Content  #11 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  #11 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #11 (line in Coconut source)
from prelude.Data.XML.Types import Document  #11 (line in Coconut source)
from prelude.Data.XML.Types import Element  #11 (line in Coconut source)
from prelude.Data.XML.Types import elementChildren  #11 (line in Coconut source)
from prelude.Data.XML.Types import elementText  #11 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #11 (line in Coconut source)
from prelude.Data.XML.Types import isNamed  #11 (line in Coconut source)
from prelude.Data.XML.Types import Name  #11 (line in Coconut source)
from prelude.Data.XML.Types import Node  #11 (line in Coconut source)
from prelude.Data.XML.Types import NodeContent  #11 (line in Coconut source)
from prelude.Data.XML.Types import NodeElement  #11 (line in Coconut source)
from prelude.Data.XML.Types import Prologue  #11 (line in Coconut source)
from prelude.Data.XML.Types import toName  #11 (line in Coconut source)
from prelude.Text.XML import fromXMLDocument  #29 (line in Coconut source)
import prelude.Text.XML as _XML  #30 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #31 (line in Coconut source)
from prelude.Text.XML.Unresolved import elementToEvents  #32 (line in Coconut source)

#: an attribute's name and value
if TYPE_CHECKING:  #35 (line in Coconut source)
    Attr = _coconut.TypeAliasType("Attr", '(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Attr = _coconut_type_alias('Attr', '(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])', _coconut.globals())  #35 (line in Coconut source)



# Reading:


def strContent(element: Element) -> str:  #41 (line in Coconut source)
    """The text that's right in an element, without its children's."""  #42 (line in Coconut source)
    return "".join(elementText(element))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strContent)  #41 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    def _text_of(content: Content) -> str:  #46 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #46 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(content)  #46 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #48 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(ContentText)(content))[0]  #48 (line in Coconut source)
            return text  #48 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #49 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ContentEntity)(content))[0]  #49 (line in Coconut source)
            return f"&{name};"  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": 'str'})  #46 (line in Coconut source)
    def _text_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #48 (line in Coconut source)
                        _coconut_match_check_0 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ContentText, 'ContentText', 1, ())  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                text = _coconut_match_set_name_text  #48 (line in Coconut source)

                return text  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ContentEntity if TYPE_CHECKING or _coconut_type(ContentEntity) is _coconut_type else _coconut_checkable(ContentEntity)):  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ContentEntity, 'ContentEntity', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                name = _coconut_match_set_name_name  #49 (line in Coconut source)

                return f"&{name};"  #49 (line in Coconut source)



        if not _coconut_match_check_0:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #46 (line in Coconut source)




def allText(element: Element) -> str:  #52 (line in Coconut source)
    """All of the text in an element."""  #53 (line in Coconut source)
    return "".join(  #54 (line in Coconut source)
        [_text_of(event.content) for event in elementToEvents(element)  #55 (line in Coconut source)
        if (isinstance)(event, EventContent)])  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allText)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def findChildren(name: _coconut.typing.Union[Name, str], element: Element) -> _coconut.typing.Sequence[Element]:  #60 (line in Coconut source)
    return _coconut_tail_call_of(named)(  #60 (line in Coconut source)
        name, elementChildren(element))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findChildren)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def findChild(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[Element]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(  #65 (line in Coconut source)
        findChildren(name, element))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findChild)  #65 (line in Coconut source)


def findElements(name: _coconut.typing.Union[Name, str], element: Element) -> _coconut.typing.Sequence[Element]:  #70 (line in Coconut source)
    """The outermost elements with a name: the element itself, or ones inside of it."""  #71 (line in Coconut source)
    return [element,] if element.elementName == name else [  #72 (line in Coconut source)
        found  #73 (line in Coconut source)
        for child in elementChildren(element)  #74 (line in Coconut source)
        for found in findElements(name, child)]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findElements)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def findElement(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[Element]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(  #79 (line in Coconut source)
        findElements(name, element))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findElement)  #79 (line in Coconut source)


def named(name: _coconut.typing.Union[Name, str], elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #84 (line in Coconut source)
    return [found for element in elements for found in isNamed(name, element)]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #84 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def firstNamed(name: _coconut.typing.Union[Name, str], elements: _coconut.typing.Sequence[Element]) -> Maybe[Element]:  #89 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(  #89 (line in Coconut source)
        named(name, elements))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstNamed)  #89 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def leafNamed(name: _coconut.typing.Union[Name, str], elements: _coconut.typing.Sequence[Element]) -> Maybe[str]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(firstNamed(name, elements).__fmap__)(strContent)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leafNamed)  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)

def manyNamed(  #99 (line in Coconut source)
    name: _coconut.typing.Union[Name, str],  #100 (line in Coconut source)
    func: _coconut.typing.Callable[[Element], Maybe[_coconut_typevar_A_0]],  #101 (line in Coconut source)
    elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #102 (line in Coconut source)
    return (tuple)((catMaybes)((map)(func, named(name, elements))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyNamed)  #99 (line in Coconut source)


def otherElements(known: _coconut.typing.Iterable[(_coconut.typing.Union[Name, str])], elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #106 (line in Coconut source)
    """The elements that have none of the names."""  #107 (line in Coconut source)
    names = set(map(toName, known))  #108 (line in Coconut source)
    return tuple((element for element in elements if element.elementName not in names))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(otherElements)  #106 (line in Coconut source)


def otherAttrs(known: _coconut.typing.Iterable[(_coconut.typing.Union[Name, str])], element: Element) -> Attributes:  #112 (line in Coconut source)
    """An element's attributes that have none of the names."""  #113 (line in Coconut source)
    names = set(map(toName, known))  #114 (line in Coconut source)
    return tuple(  #115 (line in Coconut source)
        ((name, value) for name, value in element.elementAttributes if name not in names))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(otherAttrs)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def readInt(s: str) -> Maybe[int]:  #120 (line in Coconut source)
    """The number that a str starts with."""  #121 (line in Coconut source)
    _coconut_case_match_to_0 = decimal(s.strip())  #122 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #123 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #123 (line in Coconut source)
        n = _coconut.unmatched  #123 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #123 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #123 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #123 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #123 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5[0]  #123 (line in Coconut source)
                _coconut_case_match_check_0 = True  #123 (line in Coconut source)
    if _coconut_case_match_check_0:  #123 (line in Coconut source)
        n = _coconut_match_set_name_n  #123 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #123 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((n, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n)  #123 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #124 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return nothing  #124 (line in Coconut source)


    # Making:


    if _coconut_case_match_check_0 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #122 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #122 (line in Coconut source)
                _coconut.match_already_handled()  #122 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #122 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #122 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #122 (line in Coconut source)
                    _coconut.match_already_handled()  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #122 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #122 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #122 (line in Coconut source)

    raise _coconut_MatchError('match decimal(s.strip()):', _coconut_case_match_to_0)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #120 (line in Coconut source)


def mkNAttr(name: Name, value: str) -> Attr:  #130 (line in Coconut source)
    return (name, (ContentText(value),))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNAttr)  #130 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def mkAttr(name: str, value: str) -> Attr:  #133 (line in Coconut source)
    return _coconut_tail_call_of(mkNAttr)(Name(name), value)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAttr)  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def node(  #136 (line in Coconut source)
    name: Name,  #137 (line in Coconut source)
    attributes: Attributes=(),  #138 (line in Coconut source)
    children: _coconut.typing.Sequence[Element]=()) -> Element:  #139 (line in Coconut source)
    return _coconut_tail_call_of(Element)(  #140 (line in Coconut source)
        name, tuple(attributes), tuple(map(NodeElement, children)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node)  #136 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def leaf(name: Name, text: str, attributes: Attributes=()) -> Element:  #145 (line in Coconut source)
    nodes: _coconut.typing.Sequence[Node] = (NodeContent(ContentText(text)),)  #146 (line in Coconut source)
    return _coconut_tail_call_of(Element)(name, tuple(attributes), nodes)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaf)  #145 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def mb(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], value: Maybe[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_B_0]:  #150 (line in Coconut source)
    """
    mb :: (a -> b) -> Maybe a -> [b]
    -- a list of what's made from a value, if there is one
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda x: [func(x),], value)  #155 (line in Coconut source)


# Rendering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mb)  #150 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def renderFeedWith(  #161 (line in Coconut source)
    settings: RenderSettings,  #162 (line in Coconut source)
    make: _coconut.typing.Callable[[_coconut_typevar_A_2], Element],  #163 (line in Coconut source)
    feed:  #164 (line in Coconut source)
    _coconut_typevar_A_2) -> Maybe[str]:  #165 (line in Coconut source)
    """
    renderFeedWith :: RenderSettings -> (a -> Element) -> a -> Maybe Text
    -- Nothing if there are entities in it that XML doesn't have
    """  #169 (line in Coconut source)
    _coconut_case_match_to_1 = fromXMLDocument(Document(Prologue(), make(feed)))  #170 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #171 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #171 (line in Coconut source)
            _coconut_case_match_check_1 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
        return nothing  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #172 (line in Coconut source)
            _coconut_match_set_name_document = _coconut.unmatched  #172 (line in Coconut source)
            document = _coconut.unmatched  #172 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #172 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #172 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_8[0]  #172 (line in Coconut source)
                _coconut_case_match_check_1 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_1:  #172 (line in Coconut source)
            document = _coconut_match_set_name_document  #172 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #172 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_XML.renderText(settings, document))  #172 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)

    raise _coconut_MatchError('match fromXMLDocument(Document(Prologue(), make(feed))):', _coconut_case_match_to_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFeedWith)  #161 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "Attr",  #176 (line in Coconut source)
    "strContent",  #177 (line in Coconut source)
    "allText",  #178 (line in Coconut source)
    "findChildren",  #179 (line in Coconut source)
    "findChild",  #180 (line in Coconut source)
    "findElements",  #181 (line in Coconut source)
    "findElement",  #182 (line in Coconut source)
    "named",  #183 (line in Coconut source)
    "firstNamed",  #184 (line in Coconut source)
    "leafNamed",  #185 (line in Coconut source)
    "manyNamed",  #186 (line in Coconut source)
    "otherElements",  #187 (line in Coconut source)
    "otherAttrs",  #188 (line in Coconut source)
    "readInt",  #189 (line in Coconut source)
    "mkNAttr",  #190 (line in Coconut source)
    "mkAttr",  #191 (line in Coconut source)
    "node",  #192 (line in Coconut source)
    "leaf",  #193 (line in Coconut source)
    "mb",  #194 (line in Coconut source)
    "renderFeedWith"]  #195 (line in Coconut source)
