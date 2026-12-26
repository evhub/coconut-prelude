#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1b55dc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Match.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup.Match (from the tagsoup package): checks of tags, made out of checks of
their parts. (See also (~==), in Text.HTML.TagSoup, which is often shorter.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Text.HTML.TagSoup.Type import Attribute  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagComment  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #6 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def tagOpen(  #16 (line in Coconut source)
    name: _coconut.typing.Callable[[_coconut_typevar_S_0], bool],  #17 (line in Coconut source)
    attributes: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]], bool],  #18 (line in Coconut source)
    tag: Tag[_coconut_typevar_S_0]  #19 (line in Coconut source)
    ) -> bool:  #20 (line in Coconut source)
    """
    tagOpen :: (str -> Bool) -> ([Attribute str] -> Bool) -> Tag str -> Bool
    """  #23 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        return (isinstance)(tag, TagOpen) and name(tag.name) and attributes(tag.attributes)  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(tag, TagOpen)  #24 (line in Coconut source)
        if not _coconut_tail_operand_0:  #24 (line in Coconut source)
            return _coconut_tail_operand_0  #24 (line in Coconut source)
        _coconut_tail_operand_0 = name(tag.name)  #24 (line in Coconut source)
        if not _coconut_tail_operand_0:  #24 (line in Coconut source)
            return _coconut_tail_operand_0  #24 (line in Coconut source)
        return _coconut_tail_call_of(attributes)(tag.attributes)  #24 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagOpen)  #16 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #30 (line in Coconut source)
def tagClose(name: _coconut.typing.Callable[[_coconut_typevar_S_1], bool], tag: Tag[_coconut_typevar_S_1]) -> bool:  #27 (line in Coconut source)
    """
    tagClose :: (str -> Bool) -> Tag str -> Bool
    """  #30 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        return (isinstance)(tag, TagClose) and name(tag.name)  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(tag, TagClose)  #31 (line in Coconut source)
        if not _coconut_tail_operand_1:  #31 (line in Coconut source)
            return _coconut_tail_operand_1  #31 (line in Coconut source)
        return _coconut_tail_call_of(name)(tag.name)  #31 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagClose)  #27 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def tagText(text: _coconut.typing.Callable[[_coconut_typevar_S_2], bool], tag: Tag[_coconut_typevar_S_2]) -> bool:  #34 (line in Coconut source)
    """
    tagText :: (str -> Bool) -> Tag str -> Bool
    """  #37 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        return (isinstance)(tag, TagText) and text(tag.text)  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(tag, TagText)  #38 (line in Coconut source)
        if not _coconut_tail_operand_2:  #38 (line in Coconut source)
            return _coconut_tail_operand_2  #38 (line in Coconut source)
        return _coconut_tail_call_of(text)(tag.text)  #38 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagText)  #34 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def tagComment(text: _coconut.typing.Callable[[_coconut_typevar_S_3], bool], tag: Tag[_coconut_typevar_S_3]) -> bool:  #41 (line in Coconut source)
    """
    tagComment :: (str -> Bool) -> Tag str -> Bool
    """  #44 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        return (isinstance)(tag, TagComment) and text(tag.text)  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_tail_operand_3 = (isinstance)(tag, TagComment)  #45 (line in Coconut source)
        if not _coconut_tail_operand_3:  #45 (line in Coconut source)
            return _coconut_tail_operand_3  #45 (line in Coconut source)
        return _coconut_tail_call_of(text)(tag.text)  #45 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagComment)  #41 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def tagOpenLit(name: _coconut_typevar_S_4, attributes: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[_coconut_typevar_S_4]]], bool], tag: Tag[_coconut_typevar_S_4]) -> bool:  #48 (line in Coconut source)
    """
    tagOpenLit :: Eq str => str -> ([Attribute str] -> Bool) -> Tag str -> Bool
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(tagOpen)((_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ())), attributes, tag)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagOpenLit)  #48 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def tagCloseLit(name: _coconut_typevar_S_5, tag: Tag[_coconut_typevar_S_5]) -> bool:  #55 (line in Coconut source)
    """
    tagCloseLit :: Eq str => str -> Tag str -> Bool
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(tagClose)((_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ())), tag)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagCloseLit)  #55 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def tagOpenAttrLit(name: _coconut_typevar_S_6, attribute: Attribute[_coconut_typevar_S_6], tag: Tag[_coconut_typevar_S_6]) -> bool:  #62 (line in Coconut source)
    """
    tagOpenAttrLit :: Eq str => str -> Attribute str -> Tag str -> Bool
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(tagOpenLit)(name, _coconut_partial(anyAttrLit, attribute), tag)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagOpenAttrLit)  #62 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def tagOpenAttrNameLit(name: _coconut_typevar_S_7, attribute: _coconut_typevar_S_7, value: _coconut.typing.Callable[[_coconut_typevar_S_7], bool], tag: Tag[_coconut_typevar_S_7]) -> bool:  #69 (line in Coconut source)
    """
    tagOpenAttrNameLit :: Eq str => str -> str -> (str -> Bool) -> Tag str -> Bool
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(tagOpenLit)(  #73 (line in Coconut source)
        name,  #74 (line in Coconut source)
        lambda attributes: any((key == attribute and value(x) for key, x in attributes)),  #75 (line in Coconut source)
        tag)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagOpenAttrNameLit)  #69 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def tagOpenNameLit(name: _coconut_typevar_S_8, tag: Tag[_coconut_typevar_S_8]) -> bool:  #80 (line in Coconut source)
    """
    tagOpenNameLit :: Eq str => str -> Tag str -> Bool
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(tagOpenLit)(name, const(True), tag)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagOpenNameLit)  #80 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def tagCloseNameLit(name: _coconut_typevar_S_9, tag: Tag[_coconut_typevar_S_9]) -> bool:  #87 (line in Coconut source)
    """
    tagCloseNameLit :: Eq str => str -> Tag str -> Bool
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(tagCloseLit)(name, tag)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagCloseNameLit)  #87 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #94 (line in Coconut source)

def anyAttr(check: _coconut.typing.Callable[[Attribute[_coconut_typevar_S_10]], bool], attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_10]]) -> bool:  #94 (line in Coconut source)
    """
    anyAttr :: ((str, str) -> Bool) -> [Attribute str] -> Bool
    """  #97 (line in Coconut source)
    return any(map(check, attributes))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttr)  #94 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #101 (line in Coconut source)

def anyAttrName(check: _coconut.typing.Callable[[_coconut_typevar_S_11], bool], attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_11]]) -> bool:  #101 (line in Coconut source)
    """
    anyAttrName :: (str -> Bool) -> [Attribute str] -> Bool
    """  #104 (line in Coconut source)
    return any((check(name) for name, _ in attributes))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttrName)  #101 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #108 (line in Coconut source)

def anyAttrValue(check: _coconut.typing.Callable[[_coconut_typevar_S_12], bool], attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_12]]) -> bool:  #108 (line in Coconut source)
    """
    anyAttrValue :: (str -> Bool) -> [Attribute str] -> Bool
    """  #111 (line in Coconut source)
    return any((check(value) for _, value in attributes))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttrValue)  #108 (line in Coconut source)


_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #115 (line in Coconut source)

def anyAttrLit(attribute: Attribute[_coconut_typevar_S_13], attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_13]]) -> bool:  #115 (line in Coconut source)
    """
    anyAttrLit :: Eq str => (str, str) -> [Attribute str] -> Bool
    """  #118 (line in Coconut source)
    return attribute in attributes  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttrLit)  #115 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def anyAttrNameLit(name: _coconut_typevar_S_14, attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_14]]) -> bool:  #122 (line in Coconut source)
    """
    anyAttrNameLit :: Eq str => str -> [Attribute str] -> Bool
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(anyAttrName)((_coconut_complex_partial(_coconut.operator.eq, {1: name}, 2, ())), attributes)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttrNameLit)  #122 (line in Coconut source)


_coconut_typevar_S_15 = _coconut.typing.TypeVar("_coconut_typevar_S_15", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def anyAttrValueLit(value: _coconut_typevar_S_15, attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_15]]) -> bool:  #129 (line in Coconut source)
    """
    anyAttrValueLit :: Eq str => str -> [Attribute str] -> Bool
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(anyAttrValue)((_coconut_complex_partial(_coconut.operator.eq, {1: value}, 2, ())), attributes)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyAttrValueLit)  #129 (line in Coconut source)


_coconut_typevar_S_16 = _coconut.typing.TypeVar("_coconut_typevar_S_16", infer_variance=True)  #136 (line in Coconut source)

def getTagContent(  #136 (line in Coconut source)
    name: _coconut_typevar_S_16,  #137 (line in Coconut source)
    attributes: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[_coconut_typevar_S_16]]], bool],  #138 (line in Coconut source)
    tags: _coconut.typing.Sequence[Tag[_coconut_typevar_S_16]]) -> _coconut.typing.Sequence[Tag[_coconut_typevar_S_16]]:  #139 (line in Coconut source)
    """
    getTagContent :: Eq str => str -> ([Attribute str] -> Bool) -> [Tag str] -> [Tag str]
    -- what's between the first of these elements' tags (nothing, if it's not there)
    """  #144 (line in Coconut source)
    begins = [i for i, tag in enumerate(tags) if tagOpenLit(name, attributes, tag)]  #145 (line in Coconut source)
    inside = tags[begins[0] + 1:] if begins else []  #146 (line in Coconut source)
    return list(takewhile(lambda tag: not tagCloseLit(name, tag), inside))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTagContent)  #136 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "tagOpen",  #151 (line in Coconut source)
    "tagClose",  #152 (line in Coconut source)
    "tagText",  #153 (line in Coconut source)
    "tagComment",  #154 (line in Coconut source)
    "tagOpenLit",  #155 (line in Coconut source)
    "tagCloseLit",  #156 (line in Coconut source)
    "tagOpenAttrLit",  #157 (line in Coconut source)
    "tagOpenAttrNameLit",  #158 (line in Coconut source)
    "tagOpenNameLit",  #159 (line in Coconut source)
    "tagCloseNameLit",  #160 (line in Coconut source)
    "anyAttr",  #161 (line in Coconut source)
    "anyAttrName",  #162 (line in Coconut source)
    "anyAttrValue",  #163 (line in Coconut source)
    "anyAttrLit",  #164 (line in Coconut source)
    "anyAttrNameLit",  #165 (line in Coconut source)
    "anyAttrValueLit",  #166 (line in Coconut source)
    "getTagContent"]  #167 (line in Coconut source)
