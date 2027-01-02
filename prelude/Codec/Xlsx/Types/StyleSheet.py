#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb761524a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/StyleSheet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.StyleSheet (the xlsx package): how cells can look. A cell's
style is a position in a StyleSheet's cellXfs, which has positions in its
fonts, fills, and borders. Codec.Xlsx.Formatted makes one from the formats of
cells, which is easier.

What's Nothing in Haskell is None, and a field's name doesn't start with its
type's: _cellXfFontId is fontId. Names such as "thin", a LineStyle, are
strings, without the type's name that Haskell's constructors start with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NONE  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Attribute  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Child  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Codes  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Each  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Value  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import code_in  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import listed  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import understood  #16 (line in Coconut source)
from prelude.util import unalias  #31 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    CellHorizontalAlignment = _coconut.TypeAliasType("CellHorizontalAlignment", 'T.Literal["center", "centerContinuous", "distributed", "fill", "general", "justify", "left", "right",]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    CellHorizontalAlignment = _coconut_type_alias('CellHorizontalAlignment', 'T.Literal["center", "centerContinuous", "distributed", "fill", "general", "justify", "left", "right",]', _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    CellVerticalAlignment = _coconut.TypeAliasType("CellVerticalAlignment", 'T.Literal["bottom", "center", "distributed", "justify", "top"]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    CellVerticalAlignment = _coconut_type_alias('CellVerticalAlignment', 'T.Literal["bottom", "center", "distributed", "justify", "top"]', _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    FontFamily = _coconut.TypeAliasType("FontFamily", 'T.Annotated[T.Literal["notApplicable", "roman", "swiss", "modern", "script", "decorative"], Codes({"notApplicable": "0", "roman": "1", "swiss": "2", "modern": "3", "script": "4", "decorative": "5"}),]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    FontFamily = _coconut_type_alias('FontFamily', 'T.Annotated[T.Literal["notApplicable", "roman", "swiss", "modern", "script", "decorative"], Codes({"notApplicable": "0", "roman": "1", "swiss": "2", "modern": "3", "script": "4", "decorative": "5"}),]', _coconut.globals())  #46 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    FontScheme = _coconut.TypeAliasType("FontScheme", 'T.Literal["major", "minor", "none"]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    FontScheme = _coconut_type_alias('FontScheme', 'T.Literal["major", "minor", "none"]', _coconut.globals())  #53 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    FontUnderline = _coconut.TypeAliasType("FontUnderline", 'T.Literal["single", "double", "singleAccounting", "doubleAccounting", "none"]')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    FontUnderline = _coconut_type_alias('FontUnderline', 'T.Literal["single", "double", "singleAccounting", "doubleAccounting", "none"]', _coconut.globals())  #54 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    FontVerticalAlignment = _coconut.TypeAliasType("FontVerticalAlignment", 'T.Literal["baseline", "subscript", "superscript"]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    FontVerticalAlignment = _coconut_type_alias('FontVerticalAlignment', 'T.Literal["baseline", "subscript", "superscript"]', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    LineStyle = _coconut.TypeAliasType("LineStyle", 'T.Literal["dashDot", "dashDotDot", "dashed", "dotted", "double", "hair", "medium", "mediumDashDot", "mediumDashDotDot", "mediumDashed", "none", "slantDashDot", "thick", "thin",]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    LineStyle = _coconut_type_alias('LineStyle', 'T.Literal["dashDot", "dashDotDot", "dashed", "dotted", "double", "hair", "medium", "mediumDashDot", "mediumDashDotDot", "mediumDashed", "none", "slantDashDot", "thick", "thin",]', _coconut.globals())  #58 (line in Coconut source)

if TYPE_CHECKING:  #63 (line in Coconut source)
    PatternType = _coconut.TypeAliasType("PatternType", 'T.Literal["darkDown", "darkGray", "darkGrid", "darkHorizontal", "darkTrellis", "darkUp", "darkVertical", "gray0625", "gray125", "lightDown", "lightGray", "lightGrid", "lightHorizontal", "lightTrellis", "lightUp", "lightVertical", "mediumGray", "none", "solid",]')  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    PatternType = _coconut_type_alias('PatternType', 'T.Literal["darkDown", "darkGray", "darkGrid", "darkHorizontal", "darkTrellis", "darkUp", "darkVertical", "gray0625", "gray125", "lightDown", "lightGray", "lightGrid", "lightHorizontal", "lightTrellis", "lightUp", "lightVertical", "mediumGray", "none", "solid",]', _coconut.globals())  #63 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    ReadingOrder = _coconut.TypeAliasType("ReadingOrder", 'T.Annotated[T.Literal["contextDependent", "leftToRight", "rightToLeft"], Codes({"contextDependent": "0", "leftToRight": "1", "rightToLeft": "2"}),]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    ReadingOrder = _coconut_type_alias('ReadingOrder', 'T.Annotated[T.Literal["contextDependent", "leftToRight", "rightToLeft"], Codes({"contextDependent": "0", "leftToRight": "1", "rightToLeft": "2"}),]', _coconut.globals())  #69 (line in Coconut source)

#: type FormatCode = Text
if TYPE_CHECKING:  #74 (line in Coconut source)
    FormatCode = _coconut.TypeAliasType("FormatCode", 'str')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    FormatCode = _coconut_type_alias('FormatCode', 'str', _coconut.globals())  #74 (line in Coconut source)



@deriving(Ord)  #77 (line in Coconut source)
class Color(_coconut.NamedTuple("Color", [("auto", '_coconut.typing.Optional[bool]'), ("rgb", '_coconut.typing.Optional[str]'), ("theme", '_coconut.typing.Optional[int]'), ("tint", '_coconut.typing.Optional[float]')]),  #78 (line in Coconut source)
    Part):  #83 (line in Coconut source)
    """
    data Color
    -- rgb starts with how opaque it is, as in "FFFF0000" for red (Haskell's
    -- colorARGB); auto is colorAutomatic
    """  #88 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('auto', 'rgb', 'theme', 'tint')  #78 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        auto: _coconut.typing.Optional[bool]  #78 (line in Coconut source)
        rgb: _coconut.typing.Optional[str]  #78 (line in Coconut source)
        theme: _coconut.typing.Optional[int]  #78 (line in Coconut source)
        tint: _coconut.typing.Optional[float]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (auto, rgb, theme, tint,) = _coconut.data_field_getters(4)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #78 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #78 (line in Coconut source)
        __iter_getitem__ = None  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        auto: _coconut.typing.Optional[bool]=None,  #79 (line in Coconut source)
        rgb: _coconut.typing.Optional[str]=None,  #80 (line in Coconut source)
        theme: _coconut.typing.Optional[int]=None,  #81 (line in Coconut source)
        tint: _coconut.typing.Optional[float]=None):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (auto, rgb, theme, tint))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #78 (line in Coconut source)
        _field_defaults = {"auto": __new__.__defaults__[0], "rgb": __new__.__defaults__[1], "theme": __new__.__defaults__[2], "tint": __new__.__defaults__[3]}  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('auto', 'rgb', 'theme', 'tint'))  #78 (line in Coconut source)

@deriving(Ord)  #91 (line in Coconut source)
class Font(_coconut.NamedTuple("Font", [("name", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[str], Value()]]'), ("charset", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[int], Value()]]'), ("family", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontFamily], Value()]]'), ("bold", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("b")]]'), ("italic", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("i")]]'), ("strikeThrough", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value("strike")]]'), ("outline", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("shadow", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("condense", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("extend", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[bool], Value()]]'), ("color", '_coconut.typing.Optional[Color]'), ("size", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[float], Value("sz")]]'), ("underline", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]]'), ("vertAlign", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]]'), ("scheme", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FontScheme], Value()]]')]),  #92 (line in Coconut source)
    Part):  #108 (line in Coconut source)
    """data Font"""  #109 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('name', 'charset', 'family', 'bold', 'italic', 'strikeThrough', 'outline', 'shadow', 'condense', 'extend', 'color', 'size', 'underline', 'vertAlign', 'scheme')  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        name: T.Annotated[_coconut.typing.Optional[str], Value()]  #92 (line in Coconut source)
        charset: T.Annotated[_coconut.typing.Optional[int], Value()]  #92 (line in Coconut source)
        family: T.Annotated[_coconut.typing.Optional[FontFamily], Value()]  #92 (line in Coconut source)
        bold: T.Annotated[_coconut.typing.Optional[bool], Value("b")]  #92 (line in Coconut source)
        italic: T.Annotated[_coconut.typing.Optional[bool], Value("i")]  #92 (line in Coconut source)
        strikeThrough: T.Annotated[_coconut.typing.Optional[bool], Value("strike")]  #92 (line in Coconut source)
        outline: T.Annotated[_coconut.typing.Optional[bool], Value()]  #92 (line in Coconut source)
        shadow: T.Annotated[_coconut.typing.Optional[bool], Value()]  #92 (line in Coconut source)
        condense: T.Annotated[_coconut.typing.Optional[bool], Value()]  #92 (line in Coconut source)
        extend: T.Annotated[_coconut.typing.Optional[bool], Value()]  #92 (line in Coconut source)
        color: _coconut.typing.Optional[Color]  #92 (line in Coconut source)
        size: T.Annotated[_coconut.typing.Optional[float], Value("sz")]  #92 (line in Coconut source)
        underline: T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]  #92 (line in Coconut source)
        vertAlign: T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]  #92 (line in Coconut source)
        scheme: T.Annotated[_coconut.typing.Optional[FontScheme], Value()]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, charset, family, bold, italic, strikeThrough, outline, shadow, condense, extend, color, size, underline, vertAlign, scheme,) = _coconut.data_field_getters(15)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)
    def __new__(cls,  #92 (line in Coconut source)
        name: T.Annotated[_coconut.typing.Optional[str], Value()]=None,  #93 (line in Coconut source)
        charset: T.Annotated[_coconut.typing.Optional[int], Value()]=None,  #94 (line in Coconut source)
        family: T.Annotated[_coconut.typing.Optional[FontFamily], Value()]=None,  #95 (line in Coconut source)
        bold: T.Annotated[_coconut.typing.Optional[bool], Value("b")]=None,  #96 (line in Coconut source)
        italic: T.Annotated[_coconut.typing.Optional[bool], Value("i")]=None,  #97 (line in Coconut source)
        strikeThrough: T.Annotated[_coconut.typing.Optional[bool], Value("strike")]=None,  #98 (line in Coconut source)
        outline: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #99 (line in Coconut source)
        shadow: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #100 (line in Coconut source)
        condense: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #101 (line in Coconut source)
        extend: T.Annotated[_coconut.typing.Optional[bool], Value()]=None,  #102 (line in Coconut source)
        color: _coconut.typing.Optional[Color]=None,  #103 (line in Coconut source)
        size: T.Annotated[_coconut.typing.Optional[float], Value("sz")]=None,  #104 (line in Coconut source)
        underline: T.Annotated[_coconut.typing.Optional[FontUnderline], Value("u", missing="single")]=None,  #105 (line in Coconut source)
        vertAlign: T.Annotated[_coconut.typing.Optional[FontVerticalAlignment], Value()]=None,  #106 (line in Coconut source)
        scheme: T.Annotated[_coconut.typing.Optional[FontScheme], Value()]=None):  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, charset, family, bold, italic, strikeThrough, outline, shadow, condense, extend, color, size, underline, vertAlign, scheme))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #92 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "charset": __new__.__defaults__[1], "family": __new__.__defaults__[2], "bold": __new__.__defaults__[3], "italic": __new__.__defaults__[4], "strikeThrough": __new__.__defaults__[5], "outline": __new__.__defaults__[6], "shadow": __new__.__defaults__[7], "condense": __new__.__defaults__[8], "extend": __new__.__defaults__[9], "color": __new__.__defaults__[10], "size": __new__.__defaults__[11], "underline": __new__.__defaults__[12], "vertAlign": __new__.__defaults__[13], "scheme": __new__.__defaults__[14]}  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'charset', 'family', 'bold', 'italic', 'strikeThrough', 'outline', 'shadow', 'condense', 'extend', 'color', 'size', 'underline', 'vertAlign', 'scheme'))  #92 (line in Coconut source)

@deriving(Ord)  #112 (line in Coconut source)
class FillPattern(_coconut.NamedTuple("FillPattern", [("patternType", '_coconut.typing.Optional[PatternType]'), ("fgColor", '_coconut.typing.Optional[Color]'), ("bgColor", '_coconut.typing.Optional[Color]')]),  #113 (line in Coconut source)
    Part):  #117 (line in Coconut source)
    """
    data FillPattern
    -- a solid one is filled with its fgColor
    """  #121 (line in Coconut source)


    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('patternType', 'fgColor', 'bgColor')  #113 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        patternType: _coconut.typing.Optional[PatternType]  #113 (line in Coconut source)
        fgColor: _coconut.typing.Optional[Color]  #113 (line in Coconut source)
        bgColor: _coconut.typing.Optional[Color]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (patternType, fgColor, bgColor,) = _coconut.data_field_getters(3)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #113 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #113 (line in Coconut source)
        __iter_getitem__ = None  #113 (line in Coconut source)
    def __new__(cls,  #113 (line in Coconut source)
        patternType: _coconut.typing.Optional[PatternType]=None,  #114 (line in Coconut source)
        fgColor: _coconut.typing.Optional[Color]=None,  #115 (line in Coconut source)
        bgColor: _coconut.typing.Optional[Color]=None):  #116 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (patternType, fgColor, bgColor))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #113 (line in Coconut source)
        _field_defaults = {"patternType": __new__.__defaults__[0], "fgColor": __new__.__defaults__[1], "bgColor": __new__.__defaults__[2]}  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('patternType', 'fgColor', 'bgColor'))  #113 (line in Coconut source)

@deriving(Ord)  #124 (line in Coconut source)
class Fill(_coconut.NamedTuple("Fill", [("pattern", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[FillPattern], Child("patternFill")]]')]), Part):  #125 (line in Coconut source)
    """data Fill"""  #126 (line in Coconut source)


    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('pattern',)  #125 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        pattern: T.Annotated[_coconut.typing.Optional[FillPattern], Child("patternFill")]  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #125 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #125 (line in Coconut source)
        __iter_getitem__ = None  #125 (line in Coconut source)
    def __new__(cls, pattern: T.Annotated[_coconut.typing.Optional[FillPattern], Child("patternFill")]=None):  #125 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pattern,))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #125 (line in Coconut source)
        _field_defaults = {"pattern": __new__.__defaults__[0]}  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #125 (line in Coconut source)

@deriving(Ord)  #129 (line in Coconut source)
class BorderStyle(_coconut.NamedTuple("BorderStyle", [("line", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[LineStyle], Attribute("style")]]'), ("color", '_coconut.typing.Optional[Color]')]),  #130 (line in Coconut source)
    Part):  #133 (line in Coconut source)
    """data BorderStyle"""  #134 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('line', 'color')  #130 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        line: T.Annotated[_coconut.typing.Optional[LineStyle], Attribute("style")]  #130 (line in Coconut source)
        color: _coconut.typing.Optional[Color]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, color,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #130 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #130 (line in Coconut source)
        __iter_getitem__ = None  #130 (line in Coconut source)
    def __new__(cls,  #130 (line in Coconut source)
        line: T.Annotated[_coconut.typing.Optional[LineStyle], Attribute("style")]=None,  #131 (line in Coconut source)
        color: _coconut.typing.Optional[Color]=None):  #132 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line, color))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #130 (line in Coconut source)
        _field_defaults = {"line": __new__.__defaults__[0], "color": __new__.__defaults__[1]}  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'color'))  #130 (line in Coconut source)

@deriving(Ord)  #137 (line in Coconut source)
class Border(_coconut.NamedTuple("Border", [("diagonalUp", '_coconut.typing.Optional[bool]'), ("diagonalDown", '_coconut.typing.Optional[bool]'), ("outline", '_coconut.typing.Optional[bool]'), ("start", '_coconut.typing.Optional[BorderStyle]'), ("end", '_coconut.typing.Optional[BorderStyle]'), ("left", '_coconut.typing.Optional[BorderStyle]'), ("right", '_coconut.typing.Optional[BorderStyle]'), ("top", '_coconut.typing.Optional[BorderStyle]'), ("bottom", '_coconut.typing.Optional[BorderStyle]'), ("diagonal", '_coconut.typing.Optional[BorderStyle]'), ("vertical", '_coconut.typing.Optional[BorderStyle]'), ("horizontal", '_coconut.typing.Optional[BorderStyle]')]),  #138 (line in Coconut source)
    Part):  #151 (line in Coconut source)
    """data Border"""  #152 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('diagonalUp', 'diagonalDown', 'outline', 'start', 'end', 'left', 'right', 'top', 'bottom', 'diagonal', 'vertical', 'horizontal')  #138 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        diagonalUp: _coconut.typing.Optional[bool]  #138 (line in Coconut source)
        diagonalDown: _coconut.typing.Optional[bool]  #138 (line in Coconut source)
        outline: _coconut.typing.Optional[bool]  #138 (line in Coconut source)
        start: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        end: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        left: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        right: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        top: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        bottom: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        diagonal: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        vertical: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        horizontal: _coconut.typing.Optional[BorderStyle]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diagonalUp, diagonalDown, outline, start, end, left, right, top, bottom, diagonal, vertical, horizontal,) = _coconut.data_field_getters(12)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #138 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #138 (line in Coconut source)
        __iter_getitem__ = None  #138 (line in Coconut source)
    def __new__(cls,  #138 (line in Coconut source)
        diagonalUp: _coconut.typing.Optional[bool]=None,  #139 (line in Coconut source)
        diagonalDown: _coconut.typing.Optional[bool]=None,  #140 (line in Coconut source)
        outline: _coconut.typing.Optional[bool]=None,  #141 (line in Coconut source)
        start: _coconut.typing.Optional[BorderStyle]=None,  #142 (line in Coconut source)
        end: _coconut.typing.Optional[BorderStyle]=None,  #143 (line in Coconut source)
        left: _coconut.typing.Optional[BorderStyle]=None,  #144 (line in Coconut source)
        right: _coconut.typing.Optional[BorderStyle]=None,  #145 (line in Coconut source)
        top: _coconut.typing.Optional[BorderStyle]=None,  #146 (line in Coconut source)
        bottom: _coconut.typing.Optional[BorderStyle]=None,  #147 (line in Coconut source)
        diagonal: _coconut.typing.Optional[BorderStyle]=None,  #148 (line in Coconut source)
        vertical: _coconut.typing.Optional[BorderStyle]=None,  #149 (line in Coconut source)
        horizontal: _coconut.typing.Optional[BorderStyle]=None):  #150 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (diagonalUp, diagonalDown, outline, start, end, left, right, top, bottom, diagonal, vertical, horizontal))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #138 (line in Coconut source)
        _field_defaults = {"diagonalUp": __new__.__defaults__[0], "diagonalDown": __new__.__defaults__[1], "outline": __new__.__defaults__[2], "start": __new__.__defaults__[3], "end": __new__.__defaults__[4], "left": __new__.__defaults__[5], "right": __new__.__defaults__[6], "top": __new__.__defaults__[7], "bottom": __new__.__defaults__[8], "diagonal": __new__.__defaults__[9], "vertical": __new__.__defaults__[10], "horizontal": __new__.__defaults__[11]}  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diagonalUp', 'diagonalDown', 'outline', 'start', 'end', 'left', 'right', 'top', 'bottom', 'diagonal', 'vertical', 'horizontal'))  #138 (line in Coconut source)

@deriving(Ord)  #155 (line in Coconut source)
class Alignment(_coconut.NamedTuple("Alignment", [("horizontal", '_coconut.typing.Optional[CellHorizontalAlignment]'), ("vertical", '_coconut.typing.Optional[CellVerticalAlignment]'), ("textRotation", '_coconut.typing.Optional[int]'), ("wrapText", '_coconut.typing.Optional[bool]'), ("relativeIndent", '_coconut.typing.Optional[int]'), ("indent", '_coconut.typing.Optional[int]'), ("justifyLastLine", '_coconut.typing.Optional[bool]'), ("shrinkToFit", '_coconut.typing.Optional[bool]'), ("readingOrder", '_coconut.typing.Optional[ReadingOrder]')]),  #156 (line in Coconut source)
    Part):  #166 (line in Coconut source)
    """data Alignment"""  #167 (line in Coconut source)


    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('horizontal', 'vertical', 'textRotation', 'wrapText', 'relativeIndent', 'indent', 'justifyLastLine', 'shrinkToFit', 'readingOrder')  #156 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        horizontal: _coconut.typing.Optional[CellHorizontalAlignment]  #156 (line in Coconut source)
        vertical: _coconut.typing.Optional[CellVerticalAlignment]  #156 (line in Coconut source)
        textRotation: _coconut.typing.Optional[int]  #156 (line in Coconut source)
        wrapText: _coconut.typing.Optional[bool]  #156 (line in Coconut source)
        relativeIndent: _coconut.typing.Optional[int]  #156 (line in Coconut source)
        indent: _coconut.typing.Optional[int]  #156 (line in Coconut source)
        justifyLastLine: _coconut.typing.Optional[bool]  #156 (line in Coconut source)
        shrinkToFit: _coconut.typing.Optional[bool]  #156 (line in Coconut source)
        readingOrder: _coconut.typing.Optional[ReadingOrder]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (horizontal, vertical, textRotation, wrapText, relativeIndent, indent, justifyLastLine, shrinkToFit, readingOrder,) = _coconut.data_field_getters(9)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #156 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #156 (line in Coconut source)
        __iter_getitem__ = None  #156 (line in Coconut source)
    def __new__(cls,  #156 (line in Coconut source)
        horizontal: _coconut.typing.Optional[CellHorizontalAlignment]=None,  #157 (line in Coconut source)
        vertical: _coconut.typing.Optional[CellVerticalAlignment]=None,  #158 (line in Coconut source)
        textRotation: _coconut.typing.Optional[int]=None,  #159 (line in Coconut source)
        wrapText: _coconut.typing.Optional[bool]=None,  #160 (line in Coconut source)
        relativeIndent: _coconut.typing.Optional[int]=None,  #161 (line in Coconut source)
        indent: _coconut.typing.Optional[int]=None,  #162 (line in Coconut source)
        justifyLastLine: _coconut.typing.Optional[bool]=None,  #163 (line in Coconut source)
        shrinkToFit: _coconut.typing.Optional[bool]=None,  #164 (line in Coconut source)
        readingOrder: _coconut.typing.Optional[ReadingOrder]=None):  #165 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (horizontal, vertical, textRotation, wrapText, relativeIndent, indent, justifyLastLine, shrinkToFit, readingOrder))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #156 (line in Coconut source)
        _field_defaults = {"horizontal": __new__.__defaults__[0], "vertical": __new__.__defaults__[1], "textRotation": __new__.__defaults__[2], "wrapText": __new__.__defaults__[3], "relativeIndent": __new__.__defaults__[4], "indent": __new__.__defaults__[5], "justifyLastLine": __new__.__defaults__[6], "shrinkToFit": __new__.__defaults__[7], "readingOrder": __new__.__defaults__[8]}  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('horizontal', 'vertical', 'textRotation', 'wrapText', 'relativeIndent', 'indent', 'justifyLastLine', 'shrinkToFit', 'readingOrder'))  #156 (line in Coconut source)

@deriving(Ord)  #170 (line in Coconut source)
class Protection(_coconut.NamedTuple("Protection", [("locked", '_coconut.typing.Optional[bool]'), ("hidden", '_coconut.typing.Optional[bool]')]), Part):  #171 (line in Coconut source)
    """
    data Protection
    -- what can't be done with a cell if its sheet is protected
    """  #175 (line in Coconut source)


    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('locked', 'hidden')  #171 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        locked: _coconut.typing.Optional[bool]  #171 (line in Coconut source)
        hidden: _coconut.typing.Optional[bool]  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (locked, hidden,) = _coconut.data_field_getters(2)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #171 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #171 (line in Coconut source)
        __iter_getitem__ = None  #171 (line in Coconut source)
    def __new__(cls, locked: _coconut.typing.Optional[bool]=None, hidden: _coconut.typing.Optional[bool]=None):  #171 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (locked, hidden))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #171 (line in Coconut source)
        _field_defaults = {"locked": __new__.__defaults__[0], "hidden": __new__.__defaults__[1]}  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('locked', 'hidden'))  #171 (line in Coconut source)

@deriving(Ord)  #178 (line in Coconut source)
class CellXf(_coconut.NamedTuple("CellXf", [("numFmtId", '_coconut.typing.Optional[int]'), ("fontId", '_coconut.typing.Optional[int]'), ("fillId", '_coconut.typing.Optional[int]'), ("borderId", '_coconut.typing.Optional[int]'), ("id", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[int], Attribute("xfId")]]'), ("quotePrefix", '_coconut.typing.Optional[bool]'), ("pivotButton", '_coconut.typing.Optional[bool]'), ("applyNumberFormat", '_coconut.typing.Optional[bool]'), ("applyFont", '_coconut.typing.Optional[bool]'), ("applyFill", '_coconut.typing.Optional[bool]'), ("applyBorder", '_coconut.typing.Optional[bool]'), ("applyAlignment", '_coconut.typing.Optional[bool]'), ("applyProtection", '_coconut.typing.Optional[bool]'), ("alignment", '_coconut.typing.Optional[Alignment]'), ("protection", '_coconut.typing.Optional[Protection]')]),  #179 (line in Coconut source)
    Part):  #195 (line in Coconut source)
    """data CellXf"""  #196 (line in Coconut source)


    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('numFmtId', 'fontId', 'fillId', 'borderId', 'id', 'quotePrefix', 'pivotButton', 'applyNumberFormat', 'applyFont', 'applyFill', 'applyBorder', 'applyAlignment', 'applyProtection', 'alignment', 'protection')  #179 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        numFmtId: _coconut.typing.Optional[int]  #179 (line in Coconut source)
        fontId: _coconut.typing.Optional[int]  #179 (line in Coconut source)
        fillId: _coconut.typing.Optional[int]  #179 (line in Coconut source)
        borderId: _coconut.typing.Optional[int]  #179 (line in Coconut source)
        id: T.Annotated[_coconut.typing.Optional[int], Attribute("xfId")]  #179 (line in Coconut source)
        quotePrefix: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        pivotButton: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyNumberFormat: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyFont: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyFill: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyBorder: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyAlignment: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        applyProtection: _coconut.typing.Optional[bool]  #179 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]  #179 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numFmtId, fontId, fillId, borderId, id, quotePrefix, pivotButton, applyNumberFormat, applyFont, applyFill, applyBorder, applyAlignment, applyProtection, alignment, protection,) = _coconut.data_field_getters(15)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #179 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #179 (line in Coconut source)
        __iter_getitem__ = None  #179 (line in Coconut source)
    def __new__(cls,  #179 (line in Coconut source)
        numFmtId: _coconut.typing.Optional[int]=None,  #180 (line in Coconut source)
        fontId: _coconut.typing.Optional[int]=None,  #181 (line in Coconut source)
        fillId: _coconut.typing.Optional[int]=None,  #182 (line in Coconut source)
        borderId: _coconut.typing.Optional[int]=None,  #183 (line in Coconut source)
        id: T.Annotated[_coconut.typing.Optional[int], Attribute("xfId")]=None,  #184 (line in Coconut source)
        quotePrefix: _coconut.typing.Optional[bool]=None,  #185 (line in Coconut source)
        pivotButton: _coconut.typing.Optional[bool]=None,  #186 (line in Coconut source)
        applyNumberFormat: _coconut.typing.Optional[bool]=None,  #187 (line in Coconut source)
        applyFont: _coconut.typing.Optional[bool]=None,  #188 (line in Coconut source)
        applyFill: _coconut.typing.Optional[bool]=None,  #189 (line in Coconut source)
        applyBorder: _coconut.typing.Optional[bool]=None,  #190 (line in Coconut source)
        applyAlignment: _coconut.typing.Optional[bool]=None,  #191 (line in Coconut source)
        applyProtection: _coconut.typing.Optional[bool]=None,  #192 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]=None,  #193 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]=None):  #194 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numFmtId, fontId, fillId, borderId, id, quotePrefix, pivotButton, applyNumberFormat, applyFont, applyFill, applyBorder, applyAlignment, applyProtection, alignment, protection))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #179 (line in Coconut source)
        _field_defaults = {"numFmtId": __new__.__defaults__[0], "fontId": __new__.__defaults__[1], "fillId": __new__.__defaults__[2], "borderId": __new__.__defaults__[3], "id": __new__.__defaults__[4], "quotePrefix": __new__.__defaults__[5], "pivotButton": __new__.__defaults__[6], "applyNumberFormat": __new__.__defaults__[7], "applyFont": __new__.__defaults__[8], "applyFill": __new__.__defaults__[9], "applyBorder": __new__.__defaults__[10], "applyAlignment": __new__.__defaults__[11], "applyProtection": __new__.__defaults__[12], "alignment": __new__.__defaults__[13], "protection": __new__.__defaults__[14]}  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numFmtId', 'fontId', 'fillId', 'borderId', 'id', 'quotePrefix', 'pivotButton', 'applyNumberFormat', 'applyFont', 'applyFill', 'applyBorder', 'applyAlignment', 'applyProtection', 'alignment', 'protection'))  #179 (line in Coconut source)

@deriving(Ord)  #199 (line in Coconut source)
class NumFmt(_coconut.NamedTuple("NumFmt", [("id", '_coconut.typing.Union[T.Annotated[int, Attribute("numFmtId")]]'), ("code", '_coconut.typing.Union[T.Annotated[str, Attribute("formatCode")]]')]),  #200 (line in Coconut source)
    Part):  #203 (line in Coconut source)
    """data NumFmt"""  #204 (line in Coconut source)


    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('id', 'code')  #200 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        id: T.Annotated[int, Attribute("numFmtId")]  #200 (line in Coconut source)
        code: T.Annotated[str, Attribute("formatCode")]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, code,) = _coconut.data_field_getters(2)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #200 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #200 (line in Coconut source)
        __iter_getitem__ = None  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'code'))  #200 (line in Coconut source)

@deriving(Ord)  #207 (line in Coconut source)
class Dxf(_coconut.NamedTuple("Dxf", [("font", '_coconut.typing.Optional[Font]'), ("numFmt", '_coconut.typing.Optional[NumFmt]'), ("fill", '_coconut.typing.Optional[Fill]'), ("alignment", '_coconut.typing.Optional[Alignment]'), ("border", '_coconut.typing.Optional[Border]'), ("protection", '_coconut.typing.Optional[Protection]')]),  #208 (line in Coconut source)
    Part):  #215 (line in Coconut source)
    """
    data Dxf
    -- what conditional formatting changes of a cell's format
    """  #219 (line in Coconut source)


    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('font', 'numFmt', 'fill', 'alignment', 'border', 'protection')  #208 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        font: _coconut.typing.Optional[Font]  #208 (line in Coconut source)
        numFmt: _coconut.typing.Optional[NumFmt]  #208 (line in Coconut source)
        fill: _coconut.typing.Optional[Fill]  #208 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]  #208 (line in Coconut source)
        border: _coconut.typing.Optional[Border]  #208 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (font, numFmt, fill, alignment, border, protection,) = _coconut.data_field_getters(6)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #208 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #208 (line in Coconut source)
        __iter_getitem__ = None  #208 (line in Coconut source)
    def __new__(cls,  #208 (line in Coconut source)
        font: _coconut.typing.Optional[Font]=None,  #209 (line in Coconut source)
        numFmt: _coconut.typing.Optional[NumFmt]=None,  #210 (line in Coconut source)
        fill: _coconut.typing.Optional[Fill]=None,  #211 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]=None,  #212 (line in Coconut source)
        border: _coconut.typing.Optional[Border]=None,  #213 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]=None):  #214 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (font, numFmt, fill, alignment, border, protection))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #208 (line in Coconut source)
        _field_defaults = {"font": __new__.__defaults__[0], "numFmt": __new__.__defaults__[1], "fill": __new__.__defaults__[2], "alignment": __new__.__defaults__[3], "border": __new__.__defaults__[4], "protection": __new__.__defaults__[5]}  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('font', 'numFmt', 'fill', 'alignment', 'border', 'protection'))  #208 (line in Coconut source)

class StyleSheet(_coconut.NamedTuple("StyleSheet", [("fonts", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[Font], Each("font", "fonts", counted=True)]]'), ("fills", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[Fill], Each("fill", "fills", counted=True)]]'), ("borders", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[Border], Each("border", "borders", counted=True)]]'), ("cellXfs", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[CellXf], Each("xf", "cellXfs", counted=True)]]'), ("dxfs", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[Dxf], Each("dxf", "dxfs", counted=True)]]'), ("numFmts", 'T.Mapping[int, FormatCode]')]),  #222 (line in Coconut source)
    Part):  #229 (line in Coconut source)
    """data StyleSheet"""  #230 (line in Coconut source)

    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('fonts', 'fills', 'borders', 'cellXfs', 'dxfs', 'numFmts')  #222 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        fonts: T.Annotated[_coconut.typing.Sequence[Font], Each("font", "fonts", counted=True)]  #222 (line in Coconut source)
        fills: T.Annotated[_coconut.typing.Sequence[Fill], Each("fill", "fills", counted=True)]  #222 (line in Coconut source)
        borders: T.Annotated[_coconut.typing.Sequence[Border], Each("border", "borders", counted=True)]  #222 (line in Coconut source)
        cellXfs: T.Annotated[_coconut.typing.Sequence[CellXf], Each("xf", "cellXfs", counted=True)]  #222 (line in Coconut source)
        dxfs: T.Annotated[_coconut.typing.Sequence[Dxf], Each("dxf", "dxfs", counted=True)]  #222 (line in Coconut source)
        numFmts: T.Mapping[int, FormatCode]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fonts, fills, borders, cellXfs, dxfs, numFmts,) = _coconut.data_field_getters(6)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #222 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #222 (line in Coconut source)
        __iter_getitem__ = None  #222 (line in Coconut source)
    def __new__(cls,  #222 (line in Coconut source)
        fonts: T.Annotated[_coconut.typing.Sequence[Font], Each("font", "fonts", counted=True)]=NONE,  #223 (line in Coconut source)
        fills: T.Annotated[_coconut.typing.Sequence[Fill], Each("fill", "fills", counted=True)]=NONE,  #224 (line in Coconut source)
        borders: T.Annotated[_coconut.typing.Sequence[Border], Each("border", "borders", counted=True)]=NONE,  #225 (line in Coconut source)
        cellXfs: T.Annotated[_coconut.typing.Sequence[CellXf], Each("xf", "cellXfs", counted=True)]=NONE,  #226 (line in Coconut source)
        dxfs: T.Annotated[_coconut.typing.Sequence[Dxf], Each("dxf", "dxfs", counted=True)]=NONE,  #227 (line in Coconut source)
        numFmts: T.Mapping[int, FormatCode]=frozendict()):  #228 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fonts, fills, borders, cellXfs, dxfs, numFmts))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #222 (line in Coconut source)
        _field_defaults = {"fonts": __new__.__defaults__[0], "fills": __new__.__defaults__[1], "borders": __new__.__defaults__[2], "cellXfs": __new__.__defaults__[3], "dxfs": __new__.__defaults__[4], "numFmts": __new__.__defaults__[5]}  #222 (line in Coconut source)

    @_coconut_tco  #232 (line in Coconut source)
    def __toXML__(  #232 (line in Coconut source)
        self,  #233 (line in Coconut source)
        name: str,  #234 (line in Coconut source)
        attributes: T.Mapping[str, T.Any]=frozendict(),  #235 (line in Coconut source)
        *_: T.Any  #236 (line in Coconut source)
        ) -> str:  #237 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #237 (line in Coconut source)
            name,  #238 (line in Coconut source)
            attributes,  #239 (line in Coconut source)
            listed(  #240 (line in Coconut source)
                "numFmts", [  #241 (line in Coconut source)
                    NumFmt(i, code).__toXML__("numFmt")  #243 (line in Coconut source)
                    for i, code in sorted(self.numFmts.items())],  #244 (line in Coconut source)
                True), *[  #246 (line in Coconut source)
                listed(field, [x.__toXML__(one) for x in getattr(self, field)], True)  #249 (line in Coconut source)
                for field, one in _LISTS])  #250 (line in Coconut source)


    @classmethod  #254 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> StyleSheet:  #255 (line in Coconut source)
        return _coconut_tail_call_of(cls)(*[  #255 (line in Coconut source)
                understood(tp.__fromXML__, children(element, field, one))  #257 (line in Coconut source)
                for (field, one), tp in zip(_LISTS, (Font, Fill, Border, CellXf, Dxf))],  #258 (line in Coconut source)
            numFmts=frozendict(  #260 (line in Coconut source)
                understood(  #261 (line in Coconut source)
                    _coconut_base_compose(NumFmt.__fromXML__, ((lambda fmt: (fmt.id, fmt.code)), 0, False)),  #262 (line in Coconut source)
                    children(element, "numFmts", "numFmt"))))  #263 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fonts', 'fills', 'borders', 'cellXfs', 'dxfs', 'numFmts'))  #255 (line in Coconut source)

_LISTS = [  #269 (line in Coconut source)
    ("fonts", "font"), ("fills", "fill"), ("borders", "border"),  #270 (line in Coconut source)
    ("cellXfs", "xf"), ("dxfs", "dxf")]  #271 (line in Coconut source)


def mkNumFmtPair(fmt: NumFmt) -> (_coconut.typing.Tuple[int, FormatCode]):  #275 (line in Coconut source)
    """
    mkNumFmtPair :: NumFmt -> (Int, FormatCode)
    """  #278 (line in Coconut source)
    return (fmt.id, fmt.code)  #279 (line in Coconut source)


# How numbers are written:


#: data ImpliedNumberFormat = NfGeneral | NfZero | ...
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNumFmtPair)  #275 (line in Coconut source)


if TYPE_CHECKING:  #286 (line in Coconut source)
    ImpliedNumberFormat = _coconut.TypeAliasType("ImpliedNumberFormat", 'T.Literal["general", "zero", "2Decimal", "max3Decimal", "thousandSeparator2Decimal", "percent", "percent2Decimal", "exponent2Decimal", "singleSpacedFraction", "doubleSpacedFraction", "mmDdYy", "dMmmYy", "dMmm", "mmmYy", "hMm12Hr", "hMmSs12Hr", "hMm", "hMmSs", "mdyHMm", "thousandsNegativeParens", "thousandsNegativeRed", "thousands2DecimalNegativeParens", "thousands2DecimalNegativeRed", "mmSs", "optHMmSs", "mmSs1Decimal", "exponent1Decimal", "textPlaceHolder",]')  # type: _coconut.typing.TypeAlias  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    ImpliedNumberFormat = _coconut_type_alias('ImpliedNumberFormat', 'T.Literal["general", "zero", "2Decimal", "max3Decimal", "thousandSeparator2Decimal", "percent", "percent2Decimal", "exponent2Decimal", "singleSpacedFraction", "doubleSpacedFraction", "mmDdYy", "dMmmYy", "dMmm", "mmmYy", "hMm12Hr", "hMmSs12Hr", "hMm", "hMmSs", "mdyHMm", "thousandsNegativeParens", "thousandsNegativeRed", "thousands2DecimalNegativeParens", "thousands2DecimalNegativeRed", "mmSs", "optHMmSs", "mmSs1Decimal", "exponent1Decimal", "textPlaceHolder",]', _coconut.globals())  #286 (line in Coconut source)


_STANDARD: T.Dict[str, int] = dict(zip(  #296 (line in Coconut source)
    T.get_args(unalias(ImpliedNumberFormat)),  #297 (line in Coconut source)
    (*range(0, 5), *range(9, 23), *range(37, 41), *range(45, 50))))  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)


@deriving(Ord)  #302 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('NumberFormat'))  #303 (line in Coconut source)
class _coconut_union_NumberFormat(_coconut.union_base):  #303 (line in Coconut source)
    """
    data NumberFormat = StdNumberFormat ImpliedNumberFormat | UserNumberFormat FormatCode
    -- StdNumberFormat("percent"), or a number for one that has no name here
    -- (Haskell's NfOtherImplied), and UserNumberFormat("0.0##")
    """  #308 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StdNumberFormat], _coconut.typing.Type[UserNumberFormat]], ...]]'  #303 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NumberFormat]]'  #303 (line in Coconut source)
    else:  #303 (line in Coconut source)
        _coconut_union_variants = ('StdNumberFormat', 'UserNumberFormat')  #303 (line in Coconut source)
class StdNumberFormat(_coconut_union_NumberFormat, _coconut.NamedTuple("StdNumberFormat", [("implied", '_coconut.typing.Union[ImpliedNumberFormat, int]')]), _coconut.union_variant):  #309 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('implied',)  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        implied: _coconut.typing.Union[ImpliedNumberFormat, int]  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (implied,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('implied',))  #309 (line in Coconut source)
class UserNumberFormat(_coconut_union_NumberFormat, _coconut.NamedTuple("UserNumberFormat", [("code", 'FormatCode')]), _coconut.union_variant):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('code',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        code: FormatCode  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #310 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    NumberFormat: _coconut.typing.TypeAlias = StdNumberFormat | UserNumberFormat  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    _coconut_union_NumberFormat.__union_variants__ = (StdNumberFormat, UserNumberFormat)  #303 (line in Coconut source)
    _coconut_union_NumberFormat.__union__ = _coconut_union_NumberFormat  #303 (line in Coconut source)
    NumberFormat = _coconut_union_NumberFormat  #303 (line in Coconut source)

def fmtDecimals(k: int) -> NumberFormat:  #313 (line in Coconut source)
    """
    fmtDecimals :: Int -> NumberFormat
    -- up to k decimals
    """  #317 (line in Coconut source)
    return UserNumberFormat("0." + "#" * k)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmtDecimals)  #313 (line in Coconut source)


def fmtDecimalsZeroes(k: int) -> NumberFormat:  #321 (line in Coconut source)
    """
    fmtDecimalsZeroes :: Int -> NumberFormat
    -- always k decimals
    """  #325 (line in Coconut source)
    return UserNumberFormat("0." + "0" * k)  #326 (line in Coconut source)


#: firstUserNumFmtId :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmtDecimalsZeroes)  #321 (line in Coconut source)


firstUserNumFmtId = 164  #330 (line in Coconut source)


if TYPE_CHECKING:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    def stdNumberFormatId(implied: _coconut.typing.Union[ImpliedNumberFormat, int]) -> int:  #333 (line in Coconut source)
        """
    stdNumberFormatId :: ImpliedNumberFormat -> Int
    """  #333 (line in Coconut source)

        if _coconut.isinstance(implied, int):  #338 (line in Coconut source)
            i = implied  #338 (line in Coconut source)
            return i  #338 (line in Coconut source)
        name = implied  #339 (line in Coconut source)
        return code_in(_STANDARD, name)  #339 (line in Coconut source)


else:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    @_coconut_match_params('1 implied', {"implied": '_coconut.typing.Union[ImpliedNumberFormat, int]', "return": 'int'})  #333 (line in Coconut source)
    def stdNumberFormatId(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
        """
    stdNumberFormatId :: ImpliedNumberFormat -> Int
    """  #333 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #333 (line in Coconut source)
        if not _coconut_match_check_0:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #338 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, int):  #338 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0  #338 (line in Coconut source)
                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                        _coconut_match_check_0 = True  #338 (line in Coconut source)
            if _coconut_match_check_0:  #338 (line in Coconut source)
                i = _coconut_match_set_name_i  #338 (line in Coconut source)

                return i  #338 (line in Coconut source)

        if not _coconut_match_check_0:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #339 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_0 = True  #339 (line in Coconut source)
            if _coconut_match_check_0:  #339 (line in Coconut source)
                name = _coconut_match_set_name_name  #339 (line in Coconut source)

                return _coconut_tail_call_of(code_in)(_STANDARD, name)  #339 (line in Coconut source)



        if _coconut_match_check_0 is False:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stdNumberFormatId', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)




def idToStdNumberFormat(i: int) -> Maybe[_coconut.Union[ImpliedNumberFormat, int]]:  #342 (line in Coconut source)
    """
    idToStdNumberFormat :: Int -> Maybe ImpliedNumberFormat
    """  #345 (line in Coconut source)
    return (  #346 (line in Coconut source)
        T.cast)(T.Any, (  #349 (line in Coconut source)
        nothing if i >= firstUserNumFmtId  #347 (line in Coconut source)
        else Just({n: name for name, n in _STANDARD.items()}.get(i, i))))  #348 (line in Coconut source)


#: minimalStyleSheet :: StyleSheet
if not TYPE_CHECKING: _coconut_lazy_annotate_def(idToStdNumberFormat)  #342 (line in Coconut source)


minimalStyleSheet = StyleSheet(  #353 (line in Coconut source)
    fonts=[Font(family="swiss", size=11),],  #354 (line in Coconut source)
    fills=[Fill(FillPattern("none")), Fill(FillPattern("gray125"))],  #355 (line in Coconut source)
    borders=[Border(  #356 (line in Coconut source)
        top=BorderStyle(), bottom=BorderStyle(), left=BorderStyle(), right=BorderStyle()),],  #357 (line in Coconut source)
    cellXfs=[CellXf(fontId=0, fillId=0, borderId=0),])  #359 (line in Coconut source)


__all__ = [  #363 (line in Coconut source)
    "CellHorizontalAlignment",  #364 (line in Coconut source)
    "CellVerticalAlignment",  #365 (line in Coconut source)
    "FontFamily",  #366 (line in Coconut source)
    "FontScheme",  #367 (line in Coconut source)
    "FontUnderline",  #368 (line in Coconut source)
    "FontVerticalAlignment",  #369 (line in Coconut source)
    "LineStyle",  #370 (line in Coconut source)
    "PatternType",  #371 (line in Coconut source)
    "ReadingOrder",  #372 (line in Coconut source)
    "FormatCode",  #373 (line in Coconut source)
    "Color",  #374 (line in Coconut source)
    "Font",  #375 (line in Coconut source)
    "FillPattern",  #376 (line in Coconut source)
    "Fill",  #377 (line in Coconut source)
    "BorderStyle",  #378 (line in Coconut source)
    "Border",  #379 (line in Coconut source)
    "Alignment",  #380 (line in Coconut source)
    "Protection",  #381 (line in Coconut source)
    "CellXf",  #382 (line in Coconut source)
    "NumFmt",  #383 (line in Coconut source)
    "Dxf",  #384 (line in Coconut source)
    "StyleSheet",  #385 (line in Coconut source)
    "mkNumFmtPair",  #386 (line in Coconut source)
    "ImpliedNumberFormat",  #387 (line in Coconut source)
    "NumberFormat",  #388 (line in Coconut source)
    "StdNumberFormat",  #389 (line in Coconut source)
    "UserNumberFormat",  #390 (line in Coconut source)
    "fmtDecimals",  #391 (line in Coconut source)
    "fmtDecimalsZeroes",  #392 (line in Coconut source)
    "firstUserNumFmtId",  #393 (line in Coconut source)
    "stdNumberFormatId",  #394 (line in Coconut source)
    "idToStdNumberFormat",  #395 (line in Coconut source)
    "minimalStyleSheet"]  #396 (line in Coconut source)
