#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4aa45406

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Brick/Themes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Themes: attributes that whoever uses an application can change, with an
INI file:

    [default]
    default.fg = white
    default.bg = blue

    [other]
    error.fg = #ff0000
    error.style = [bold, underline]

which loadCustomizations reads, for the names that the application's Theme has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.foldable import mapM  #20 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Brick.AttrMap import AttrMap  #23 (line in Coconut source)
from prelude.Brick.AttrMap import AttrName  #23 (line in Coconut source)
from prelude.Brick.AttrMap import attrMap  #23 (line in Coconut source)
from prelude.Brick.AttrMap import attrNameComponents  #23 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #24 (line in Coconut source)
from prelude.Data.Ini.Config import IniParser  #25 (line in Coconut source)
from prelude.Data.Ini.Config import SectionParser  #25 (line in Coconut source)
from prelude.Data.Ini.Config import fieldMbOf  #25 (line in Coconut source)
from prelude.Data.Ini.Config import parseIniFile  #25 (line in Coconut source)
from prelude.Data.Ini.Config import sectionMb  #25 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #26 (line in Coconut source)
from prelude.Data.Text.IO import readFile  #27 (line in Coconut source)
from prelude.Data.Text.IO import writeFile  #27 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Default  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import KeepCurrent  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import MaybeDefault  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import blink  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import bold  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import dim  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import italic  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import reverseVideo  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import standout  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import strikethrough  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import underline  #28 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import black  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import blue  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlack  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlue  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightCyan  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightGreen  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightMagenta  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightRed  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightWhite  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightYellow  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import cyan  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import green  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import magenta  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import red  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import rgbColor  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import white  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import yellow  #32 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color240 import color240CodeToRGB  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

def _first(x: Maybe[_coconut_typevar_A_0], y: Maybe[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #39 (line in Coconut source)
    return x if (isinstance)(x, Just) else y  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #39 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_CustomAttr(_coconut.data_ops, _coconut.typing.NamedTuple("CustomAttr", [("customFg", 'Maybe[MaybeDefault[Color]]'), ("customBg", 'Maybe[MaybeDefault[Color]]'), ("customStyle", 'Maybe[Style]')])):  #42 (line in Coconut source)
        pass  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_data_fields_CustomAttr = _coconut.typing.NamedTuple("CustomAttr", [("customFg", 'Maybe[MaybeDefault[Color]]'), ("customBg", 'Maybe[MaybeDefault[Color]]'), ("customStyle", 'Maybe[Style]')])  #42 (line in Coconut source)
class CustomAttr(_coconut_data_fields_CustomAttr):  #42 (line in Coconut source)
    """
    data CustomAttr = CustomAttr {customFg, customBg :: Maybe (MaybeDefault Color), customStyle :: Maybe Style}
    -- instance Monoid CustomAttr
    """  #50 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('customFg', 'customBg', 'customStyle')  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        customFg: Maybe[MaybeDefault[Color]]  #42 (line in Coconut source)
        customBg: Maybe[MaybeDefault[Color]]  #42 (line in Coconut source)
        customStyle: Maybe[Style]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (customFg, customBg, customStyle,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        customFg: Maybe[MaybeDefault[Color]]=nothing,  #43 (line in Coconut source)
        customBg: Maybe[MaybeDefault[Color]]=nothing,  #44 (line in Coconut source)
        customStyle: Maybe[Style]=nothing):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (customFg, customBg, customStyle))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #42 (line in Coconut source)
        _field_defaults = {"customFg": __new__.__defaults__[0], "customBg": __new__.__defaults__[1], "customStyle": __new__.__defaults__[2]}  #42 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    def __mempty__() -> CustomAttr:  #53 (line in Coconut source)
        return CustomAttr()  #53 (line in Coconut source)


    def __mappend__(self, other: CustomAttr) -> CustomAttr:  #55 (line in Coconut source)
        return CustomAttr(  #56 (line in Coconut source)
            _first(self.customFg, other.customFg),  #57 (line in Coconut source)
            _first(self.customBg, other.customBg),  #58 (line in Coconut source)
            _first(self.customStyle, other.customStyle))  #59 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __add__(self, other: CustomAttr) -> CustomAttr:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('customFg', 'customBg', 'customStyle'))  #62 (line in Coconut source)

class Theme(_coconut.typing.NamedTuple("Theme", [("themeDefaultAttr", 'Attr'), ("themeDefaultMapping", 'T.Any'), ("themeCustomDefaultAttr", 'Maybe[CustomAttr]'), ("themeCustomMapping", 'T.Any')])):  #65 (line in Coconut source)
    """
    data Theme = Theme {themeDefaultAttr :: Attr, themeDefaultMapping :: Map AttrName Attr,
        themeCustomDefaultAttr :: Maybe CustomAttr, themeCustomMapping :: Map AttrName CustomAttr}
    """  #74 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('themeDefaultAttr', 'themeDefaultMapping', 'themeCustomDefaultAttr', 'themeCustomMapping')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        themeDefaultAttr: Attr  #65 (line in Coconut source)
        themeDefaultMapping: T.Any  #65 (line in Coconut source)
        themeCustomDefaultAttr: Maybe[CustomAttr]  #65 (line in Coconut source)
        themeCustomMapping: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (themeDefaultAttr, themeDefaultMapping, themeCustomDefaultAttr, themeCustomMapping,) = _coconut.data_field_getters(4)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls,  #65 (line in Coconut source)
        themeDefaultAttr: Attr,  #66 (line in Coconut source)
        themeDefaultMapping: T.Any,  #67 (line in Coconut source)
        themeCustomDefaultAttr: Maybe[CustomAttr]=nothing,  #68 (line in Coconut source)
        themeCustomMapping: T.Any=frozendict()):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (themeDefaultAttr, themeDefaultMapping, themeCustomDefaultAttr, themeCustomMapping))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #65 (line in Coconut source)
        _field_defaults = {"themeCustomDefaultAttr": __new__.__defaults__[0], "themeCustomMapping": __new__.__defaults__[1]}  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('themeDefaultAttr', 'themeDefaultMapping', 'themeCustomDefaultAttr', 'themeCustomMapping'))  #65 (line in Coconut source)

class ThemeDocumentation(_coconut.typing.NamedTuple("ThemeDocumentation", [("themeDescriptions", 'T.Any')])):  #77 (line in Coconut source)
    """newtype ThemeDocumentation = ThemeDocumentation {themeDescriptions :: Map AttrName Text}"""  #78 (line in Coconut source)


#: customFgL, customBgL, customStyleL :: Lens' CustomAttr
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('themeDescriptions',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        themeDescriptions: T.Any  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (themeDescriptions,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('themeDescriptions',))  #77 (line in Coconut source)

customFgL = field("customFg")  #82 (line in Coconut source)
customBgL = field("customBg")  #83 (line in Coconut source)
customStyleL = field("customStyle")  #84 (line in Coconut source)

#: themeDefaultAttrL, themeDefaultMappingL, themeCustomDefaultAttrL, themeCustomMappingL :: Lens' Theme
themeDefaultAttrL = field("themeDefaultAttr")  #87 (line in Coconut source)
themeDefaultMappingL = field("themeDefaultMapping")  #88 (line in Coconut source)
themeCustomDefaultAttrL = field("themeCustomDefaultAttr")  #89 (line in Coconut source)
themeCustomMappingL = field("themeCustomMapping")  #90 (line in Coconut source)

#: themeDescriptionsL :: Lens' ThemeDocumentation (Map AttrName Text)
themeDescriptionsL = field("themeDescriptions")  #93 (line in Coconut source)


def newTheme(default: Attr, mapping: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]) -> Theme:  #96 (line in Coconut source)
    """newTheme :: Attr -> [(AttrName, Attr)] -> Theme"""  #97 (line in Coconut source)
    return Theme(default, frozendict(mapping))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTheme)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def themeToAttrMap(theme: Theme) -> AttrMap:  #101 (line in Coconut source)
    """themeToAttrMap :: Theme -> AttrMap"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(attrMap)(maybe(theme.themeDefaultAttr, _coconut_partial(_customized, theme.themeDefaultAttr), theme.themeCustomDefaultAttr), [  #103 (line in Coconut source)
        (name, _customized(attr, theme.themeCustomMapping.get(name, CustomAttr())))  #104 (line in Coconut source)
        for name, attr in theme.themeDefaultMapping.items()])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(themeToAttrMap)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _customized(attr: Attr, custom: CustomAttr) -> Attr:  #109 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(  #109 (line in Coconut source)
        attrForeColor=fromMaybe(attr.attrForeColor, custom.customFg),  #110 (line in Coconut source)
        attrBackColor=fromMaybe(attr.attrBackColor, custom.customBg),  #111 (line in Coconut source)
        attrStyle=maybe(attr.attrStyle, SetTo, custom.customStyle))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_customized)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def applyCustomizations(default: Maybe[CustomAttr], custom: _coconut.typing.Callable[[AttrName], Maybe[CustomAttr]], theme: Theme) -> Theme:  #116 (line in Coconut source)
    """applyCustomizations :: Maybe CustomAttr -> (AttrName -> Maybe CustomAttr) -> Theme -> Theme"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(theme._replace)(themeCustomDefaultAttr=default, themeCustomMapping=frozendict(  #118 (line in Coconut source)
        ((name, found.x)  #119 (line in Coconut source)
        for name in theme.themeDefaultMapping  #120 (line in Coconut source)
        for found in [custom(name),] if  #121 (line in Coconut source)
        (isinstance)(found, Just))))  #122 (line in Coconut source)


# Files:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCustomizations)  #116 (line in Coconut source)


_COLORS: T.Tuple[(_coconut.typing.Tuple[Color, str]), ...] = (  #128 (line in Coconut source)
    (black, "black"), (red, "red"), (green, "green"), (yellow, "yellow"), (blue, "blue"), (magenta, "magenta"),  #129 (line in Coconut source)
    (cyan, "cyan"), (white, "white"), (brightBlack, "brightBlack"), (brightRed, "brightRed"),  #130 (line in Coconut source)
    (brightGreen, "brightGreen"), (brightYellow, "brightYellow"), (brightBlue, "brightBlue"),  #131 (line in Coconut source)
    (brightMagenta, "brightMagenta"), (brightCyan, "brightCyan"), (brightWhite, "brightWhite"))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

_STYLES: T.Tuple[(_coconut.typing.Tuple[str, Style]), ...] = (  #135 (line in Coconut source)
    ("standout", standout), ("underline", underline), ("strikethrough", strikethrough),  #136 (line in Coconut source)
    ("reverseVideo", reverseVideo), ("blink", blink), ("dim", dim), ("bold", bold), ("italic", italic))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _parse_color(text: str) -> Either[str, MaybeDefault[Color]]:  #141 (line in Coconut source)
    name = text.strip().lower()  #142 (line in Coconut source)
    _coconut_case_match_to_0 = name  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
    if _coconut_case_match_to_0 == "default":  #144 (line in Coconut source)
        _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Default())  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_sentinel  #146 (line in Coconut source)
            digits = _coconut_sentinel  #146 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.str)) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0.startswith("#")):  #146 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[1:]  #146 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_match_temp_0  #146 (line in Coconut source)
            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0:  #146 (line in Coconut source)
            digits = _coconut_match_set_name_digits  #146 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(digits) == 6 and all((c in "0123456789abcdef" for c in digits))):  #146 (line in Coconut source)
            _coconut_case_match_check_0 = False  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                assert len(digits) == 6 and all((c in "0123456789abcdef" for c in digits))  #146 (line in Coconut source)
            return _coconut_tail_call_of(Right)(SetTo(rgbColor(*bytes.fromhex(digits))))  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            try: assert name not in ("default",)  #148 (line in Coconut source)
            finally: pass  #148 (line in Coconut source)
        found = [color for color, other in _COLORS if other.lower() == name]  #149 (line in Coconut source)
        if found:  #150 (line in Coconut source)
            return _coconut_tail_call_of(Right)(SetTo(found[0]))  #150 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f'Invalid color: "{name}"')  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_color)  #141 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _parse_style(text: str) -> Either[str, Style]:  #153 (line in Coconut source)
    """One, or several between brackets."""  #154 (line in Coconut source)
    name = text.strip().lower()  #155 (line in Coconut source)
    if name.startswith("[") and name.endswith("]"):  #156 (line in Coconut source)
        parsed: Either[str, T.List[Style]] = traverse(_one_style, [  #157 (line in Coconut source)
            part.strip() for part in name[1:-1].split(",") if part.strip()])  #158 (line in Coconut source)
        return _coconut_tail_call_of(parsed.__fmap__)(lambda styles: reduce((_coconut.operator.or_), styles, 0))  #160 (line in Coconut source)
    return _coconut_tail_call_of(_one_style)(name)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_style)  #153 (line in Coconut source)


def _one_style(name: str) -> Either[str, Style]:  #164 (line in Coconut source)
    return next(  #164 (line in Coconut source)
        (Right(style) for other, style in _STYLES if other.lower() == name), Left(f'Invalid style: "{name}"'))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_style)  #164 (line in Coconut source)


@do  #169 (line in Coconut source)
async def _custom_attr(name: str) -> SectionParser[Maybe[CustomAttr]]:  #170 (line in Coconut source)
    foreground = await fieldMbOf(name + ".fg", _parse_color)  #171 (line in Coconut source)
    background = await fieldMbOf(name + ".bg", _parse_color)  #172 (line in Coconut source)
    style = await fieldMbOf(name + ".style", _parse_style)  #173 (line in Coconut source)
    custom = CustomAttr(foreground, background, style)  #174 (line in Coconut source)
    return pure(nothing if custom == CustomAttr() else Just(custom))  #175 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_custom_attr)  #169 (line in Coconut source)


def _field_name(name: AttrName) -> str:  #178 (line in Coconut source)
    return ".".join(attrNameComponents(name))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_name)  #178 (line in Coconut source)


@do  #181 (line in Coconut source)
async def _theme(theme: Theme) -> IniParser[Theme]:  #182 (line in Coconut source)
    names = list(theme.themeDefaultMapping)  #183 (line in Coconut source)
    default = await sectionMb("default", _custom_attr("default"))  #184 (line in Coconut source)
    others = await sectionMb("other", mapM(lambda name: _custom_attr(_field_name(name)), names))  #185 (line in Coconut source)
    found = dict(zip(names, fromMaybe([], others)))  #186 (line in Coconut source)
    return pure(applyCustomizations(fromMaybe(nothing, default), lambda name: found.get(name, nothing), theme))  #187 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_theme)  #181 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def loadCustomizations(path: str, theme: Theme) -> IO[Either[str, Theme]]:  #190 (line in Coconut source)
    """loadCustomizations :: FilePath -> Theme -> IO (Either String Theme)"""  #191 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(lambda text: parseIniFile(text, _theme(theme)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadCustomizations)  #190 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _show_color(color: MaybeDefault[Color]) -> str:  #195 (line in Coconut source)
    _coconut_case_match_to_1 = color  #196 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #197 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #197 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Default):  #197 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Default, 'Default', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #197 (line in Coconut source)
            _coconut_case_match_check_1 = True  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #197 (line in Coconut source)
        return "default"  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, KeepCurrent):  #198 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, KeepCurrent, 'KeepCurrent', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #198 (line in Coconut source)
                _coconut_case_match_check_1 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
            return _coconut_tail_call_of(error)("a theme's file can't have KeepCurrent")  #198 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #199 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #199 (line in Coconut source)
            code = _coconut_sentinel  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, SetTo):  #199 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #199 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Color240):  #199 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_5[0]  #199 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_1:  #199 (line in Coconut source)
            code = _coconut_match_set_name_code  #199 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #199 (line in Coconut source)
            return _coconut_tail_call_of(_hex)(fromMaybe((0, 0, 0), color240CodeToRGB(code)))  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
        if not TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, SetTo)  #200 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #200 (line in Coconut source)
                r = _coconut_sentinel  #200 (line in Coconut source)
                g = _coconut_sentinel  #200 (line in Coconut source)
                b = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, SetTo):  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #200 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, RGBColor):  #200 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #200 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_8[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_8[1]  #200 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[2]  #200 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_1:  #200 (line in Coconut source)
                r = _coconut_match_set_name_r  #200 (line in Coconut source)
                g = _coconut_match_set_name_g  #200 (line in Coconut source)
                b = _coconut_match_set_name_b  #200 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
            return _coconut_tail_call_of(_hex)((r, g, b))  #200 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
                try: assert not _coconut.isinstance(color, (_coconut.unhandled_data_type(Default, 0)[0] or Default, _coconut.unhandled_data_type(KeepCurrent, 0)[0] or KeepCurrent))  #201 (line in Coconut source)
                finally: pass  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, SetTo):  #201 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #201 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ISOColor):  #201 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #201 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                try: assert _coconut.isinstance(color, SetTo)  #201 (line in Coconut source)
                finally: pass  #201 (line in Coconut source)
            return next((name for other, name in _COLORS if color == SetTo(other)))  #201 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Default, 0)[0] or Default) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(KeepCurrent, 0)[0] or KeepCurrent):  #196 (line in Coconut source)
                _coconut.match_already_handled()  #196 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(SetTo, 1)[0] or SetTo):  #196 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #196 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(SetTo)(_coconut_case_match_to_1)[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Color240, 1)[0] or Color240) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor):  #196 (line in Coconut source)
                    _coconut.match_already_handled()  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #196 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #196 (line in Coconut source)
            else:  #196 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #196 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #196 (line in Coconut source)

    raise _coconut_MatchError('match color:', _coconut_case_match_to_1)  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_color)  #195 (line in Coconut source)


def _hex(rgb: (_coconut.typing.Tuple[int, int, int])) -> str:  #204 (line in Coconut source)
    return "#" + bytes(rgb).hex()  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex)  #204 (line in Coconut source)


def _show_style(style: Style) -> str:  #207 (line in Coconut source)
    _coconut_where_names_0 = [name for name, value in _STYLES if value & style]  #209 (line in Coconut source)


    return _coconut_where_names_0[0] if len(_coconut_where_names_0) == 1 else f"[{', '.join(_coconut_where_names_0)}]"  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_style)  #207 (line in Coconut source)


def _show_attr(name: str, custom: CustomAttr) -> T.List[str]:  #212 (line in Coconut source)
    return [f"{name}.{part} = {shown.x}"  #213 (line in Coconut source)
        for part, shown in [  #214 (line in Coconut source)
            ("fg", custom.customFg.__fmap__(_show_color)),  #215 (line in Coconut source)
            ("bg", custom.customBg.__fmap__(_show_color)),  #216 (line in Coconut source)
            ("style", custom.customStyle.__fmap__(_show_style))] if  #217 (line in Coconut source)
        (isinstance)(shown, Just)]  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_attr)  #212 (line in Coconut source)


def _show_section(name: str, lines: T.List[str]) -> str:  #223 (line in Coconut source)
    return (f"[{name}]\n" + "".join((f"{x}\n" for x in lines)) if lines else "")  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_section)  #223 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def saveCustomizations(path: str, theme: Theme) -> IO[Unit]:  #228 (line in Coconut source)
    """saveCustomizations :: FilePath -> Theme -> IO () -- only what isn't the default"""  #229 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _show_section(  #230 (line in Coconut source)
        "default", maybe([], _coconut_partial(_show_attr, "default"), theme.themeCustomDefaultAttr)  #231 (line in Coconut source)
        ) + _show_section("other", [  #232 (line in Coconut source)
        line  #233 (line in Coconut source)
        for name in theme.themeDefaultMapping  #234 (line in Coconut source)
        if name in theme.themeCustomMapping  #235 (line in Coconut source)
        for line in _show_attr(_field_name(name), theme.themeCustomMapping[name])]))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveCustomizations)  #228 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def saveTheme(path: str, theme: Theme) -> IO[Unit]:  #240 (line in Coconut source)
    """saveTheme :: FilePath -> Theme -> IO () -- all of it"""  #241 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _show_section(  #242 (line in Coconut source)
        "default", _show_attr("default", fromMaybe(_as_custom(theme.themeDefaultAttr), theme.themeCustomDefaultAttr))  #243 (line in Coconut source)
        ) + _show_section("other", [  #244 (line in Coconut source)
        line  #245 (line in Coconut source)
        for name, attr in theme.themeDefaultMapping.items()  #246 (line in Coconut source)
        for line in _show_attr(_field_name(name), theme.themeCustomMapping.get(name, _as_custom(attr)))]))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTheme)  #240 (line in Coconut source)


def _as_custom(attr: Attr) -> CustomAttr:  #251 (line in Coconut source)
    return CustomAttr(  #251 (line in Coconut source)
        Just(attr.attrForeColor),  #252 (line in Coconut source)
        Just(attr.attrBackColor),  #253 (line in Coconut source)
        Just(attr.attrStyle.value) if (isinstance)(attr.attrStyle, SetTo) else nothing)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_custom)  #251 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "CustomAttr",  #259 (line in Coconut source)
    "Theme",  #260 (line in Coconut source)
    "ThemeDocumentation",  #261 (line in Coconut source)
    "customFgL",  #262 (line in Coconut source)
    "customBgL",  #263 (line in Coconut source)
    "customStyleL",  #264 (line in Coconut source)
    "themeDefaultAttrL",  #265 (line in Coconut source)
    "themeDefaultMappingL",  #266 (line in Coconut source)
    "themeCustomDefaultAttrL",  #267 (line in Coconut source)
    "themeCustomMappingL",  #268 (line in Coconut source)
    "themeDescriptionsL",  #269 (line in Coconut source)
    "newTheme",  #270 (line in Coconut source)
    "themeToAttrMap",  #271 (line in Coconut source)
    "applyCustomizations",  #272 (line in Coconut source)
    "loadCustomizations",  #273 (line in Coconut source)
    "saveCustomizations",  #274 (line in Coconut source)
    "saveTheme"]  #275 (line in Coconut source)
