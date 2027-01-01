#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3833004

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/RichText.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.RichText (the xlsx package): text in a cell of which parts
look different.

    CellRich([RichTextRun("Very "), RichTextRun("bold", RunProperties(bold=True))])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Content  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Value  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import child  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import text_element  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import text_in  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import Color  #14 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import FontFamily  #14 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import FontScheme  #14 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import FontUnderline  #14 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import FontVerticalAlignment  #14 (line in Coconut source)


@deriving(Ord)  #19 (line in Coconut source)
class RunProperties(_coconut.NamedTuple("RunProperties", [("font", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[str], Value("rFont")]]'), ("charset", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[int], Value()]]'), ("fontFamily", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontFamily], Value("family")]]'), ("bold", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("b")]]'), ("italic", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("i")]]'), ("strikeThrough", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("strike")]]'), ("outline", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("shadow", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("condense", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("extend", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("color", '_coconut.typing.Optional[Color]'), ("size", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[float], Value("sz")]]'), ("underline", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]]'), ("vertAlign", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]]'), ("scheme", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontScheme], Value()]]')]),  #20 (line in Coconut source)
    Part):  #36 (line in Coconut source)
    """
    data RunProperties
    -- a Monoid, in which what the second one says goes before the first
    """  #40 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('font', 'charset', 'fontFamily', 'bold', 'italic', 'strikeThrough', 'outline', 'shadow', 'condense', 'extend', 'color', 'size', 'underline', 'vertAlign', 'scheme')  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        font: T.Annotated[_coconut.typing.Optional[str], Value("rFont")]  #20 (line in Coconut source)
        charset: T.Annotated[_coconut.typing.Optional[int], Value()]  #20 (line in Coconut source)
        fontFamily: T.Annotated[_coconut.typing.Optional[FontFamily], Value("family")]  #20 (line in Coconut source)
        bold: T.Annotated[_coconut.typing.Optional[bool], Value("b")]  #20 (line in Coconut source)
        italic: T.Annotated[_coconut.typing.Optional[bool], Value("i")]  #20 (line in Coconut source)
        strikeThrough: T.Annotated[_coconut.typing.Optional[bool], Value("strike")]  #20 (line in Coconut source)
        outline: T.Annotated[_coconut.typing.Optional[bool], Value()]  #20 (line in Coconut source)
        shadow: T.Annotated[_coconut.typing.Optional[bool], Value()]  #20 (line in Coconut source)
        condense: T.Annotated[_coconut.typing.Optional[bool], Value()]  #20 (line in Coconut source)
        extend: T.Annotated[_coconut.typing.Optional[bool], Value()]  #20 (line in Coconut source)
        color: _coconut.typing.Optional[Color]  #20 (line in Coconut source)
        size: T.Annotated[_coconut.typing.Optional[float], Value("sz")]  #20 (line in Coconut source)
        underline: T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]  #20 (line in Coconut source)
        vertAlign: T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]  #20 (line in Coconut source)
        scheme: T.Annotated[_coconut.typing.Optional[FontScheme], Value()]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (font, charset, fontFamily, bold, italic, strikeThrough, outline, shadow, condense, extend, color, size, underline, vertAlign, scheme,) = _coconut.data_field_getters(15)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    def __new__(cls,  #20 (line in Coconut source)
        font: T.Annotated[_coconut.typing.Optional[str], Value("rFont")]=None,  #21 (line in Coconut source)
        charset: T.Annotated[_coconut.typing.Optional[int], Value()]=None,  #22 (line in Coconut source)
        fontFamily: T.Annotated[_coconut.typing.Optional[FontFamily], Value("family")]=None,  #23 (line in Coconut source)
        bold: T.Annotated[_coconut.typing.Optional[bool], Value("b")]=None,  #24 (line in Coconut source)
        italic: T.Annotated[_coconut.typing.Optional[bool], Value("i")]=None,  #25 (line in Coconut source)
        strikeThrough: T.Annotated[_coconut.typing.Optional[bool], Value("strike")]=None,  #26 (line in Coconut source)
        outline: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #27 (line in Coconut source)
        shadow: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #28 (line in Coconut source)
        condense: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #29 (line in Coconut source)
        extend: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #30 (line in Coconut source)
        color: _coconut.typing.Optional[Color]=None,  #31 (line in Coconut source)
        size: T.Annotated[_coconut.typing.Optional[float], Value("sz")]=None,  #32 (line in Coconut source)
        underline: T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]=None,  #33 (line in Coconut source)
        vertAlign: T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]=None,  #34 (line in Coconut source)
        scheme: T.Annotated[_coconut.typing.Optional[FontScheme], Value()]=None):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (font, charset, fontFamily, bold, italic, strikeThrough, outline, shadow, condense, extend, color, size, underline, vertAlign, scheme))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #20 (line in Coconut source)
        _field_defaults = {"font": __new__.__defaults__[0], "charset": __new__.__defaults__[1], "fontFamily": __new__.__defaults__[2], "bold": __new__.__defaults__[3], "italic": __new__.__defaults__[4], "strikeThrough": __new__.__defaults__[5], "outline": __new__.__defaults__[6], "shadow": __new__.__defaults__[7], "condense": __new__.__defaults__[8], "extend": __new__.__defaults__[9], "color": __new__.__defaults__[10], "size": __new__.__defaults__[11], "underline": __new__.__defaults__[12], "vertAlign": __new__.__defaults__[13], "scheme": __new__.__defaults__[14]}  #20 (line in Coconut source)

    @_coconut_tco  #42 (line in Coconut source)
    def __mappend__(self, other: RunProperties) -> RunProperties:  #42 (line in Coconut source)
        return _coconut_tail_call_of(RunProperties)(  #43 (line in Coconut source)
            *T.cast(T.Any, [a if b is None else b for a, b in zip(self, other)]))  #44 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __mempty__() -> RunProperties:  #48 (line in Coconut source)
        return _coconut_tail_call_of(RunProperties)()  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('font', 'charset', 'fontFamily', 'bold', 'italic', 'strikeThrough', 'outline', 'shadow', 'condense', 'extend', 'color', 'size', 'underline', 'vertAlign', 'scheme'))  #48 (line in Coconut source)

@deriving(Ord)  #51 (line in Coconut source)
class RichTextRun(_coconut.NamedTuple("RichTextRun", [("text", '_coconut.typing.Union[T.Annotated[str, Content("t")]]'), ("properties", '_coconut.typing.Optional[RunProperties]')]),  #52 (line in Coconut source)
    Part):  #55 (line in Coconut source)
    """
    data RichTextRun
    """  #58 (line in Coconut source)

    # (its properties have to come first)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('text', 'properties')  #52 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        text: T.Annotated[str, Content("t")]  #52 (line in Coconut source)
        properties: _coconut.typing.Optional[RunProperties]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, properties,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #52 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #52 (line in Coconut source)
        __iter_getitem__ = None  #52 (line in Coconut source)
    def __new__(cls,  #52 (line in Coconut source)
        text: T.Annotated[str, Content("t")],  #53 (line in Coconut source)
        properties: _coconut.typing.Optional[RunProperties]=None):  #54 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (text, properties))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #52 (line in Coconut source)
        _field_defaults = {"properties": __new__.__defaults__[0]}  #52 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #61 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #61 (line in Coconut source)
            name, {},  #62 (line in Coconut source)
            "" if self.properties is None else self.properties.__toXML__("rPr"),  #64 (line in Coconut source)
            text_element("t", self.text))  #65 (line in Coconut source)


    @classmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> RichTextRun:  #69 (line in Coconut source)
        _coconut_where_found_0 = child(element, "rPr")  #73 (line in Coconut source)


        return _coconut_tail_call_of(cls)(  #69 (line in Coconut source)
            "".join(map(text_in, children(element, "t"))),  #70 (line in Coconut source)
            None if _coconut_where_found_0 is None else RunProperties.__fromXML__(_coconut_where_found_0))  #71 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'properties'))  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def applyRunProperties(properties: RunProperties, run: RichTextRun) -> RichTextRun:  #76 (line in Coconut source)
    """
    applyRunProperties :: RunProperties -> RichTextRun -> RichTextRun
    -- those that the run has already go before these
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(run._replace)(  #81 (line in Coconut source)
        properties=(  #82 (line in Coconut source)
            properties if run.properties is None  #83 (line in Coconut source)
            else properties.__mappend__(run.properties)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyRunProperties)  #76 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "RunProperties",  #90 (line in Coconut source)
    "RichTextRun",  #91 (line in Coconut source)
    "applyRunProperties"]  #92 (line in Coconut source)
