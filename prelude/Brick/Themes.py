#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c854c39

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
from prelude.Brick.AttrMap import AttrMap  #33 (line in Coconut source)
from prelude.Brick.AttrMap import AttrName  #33 (line in Coconut source)
from prelude.Brick.AttrMap import attrMap  #33 (line in Coconut source)
from prelude.Brick.AttrMap import attrNameComponents  #33 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #34 (line in Coconut source)
from prelude.Data.Ini.Config import IniParser  #35 (line in Coconut source)
from prelude.Data.Ini.Config import SectionParser  #35 (line in Coconut source)
from prelude.Data.Ini.Config import fieldMbOf  #35 (line in Coconut source)
from prelude.Data.Ini.Config import parseIniFile  #35 (line in Coconut source)
from prelude.Data.Ini.Config import sectionMb  #35 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #42 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import readFile  #43 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import writeFile  #43 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Default  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import KeepCurrent  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import MaybeDefault  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import blink  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import bold  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import dim  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import italic  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import reverseVideo  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import standout  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import strikethrough  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import underline  #44 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import black  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import blue  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlack  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlue  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightCyan  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightGreen  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightMagenta  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightRed  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightWhite  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightYellow  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import cyan  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import green  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import magenta  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import red  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import rgbColor  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import white  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import yellow  #59 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color240 import color240CodeToRGB  #82 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #85 (line in Coconut source)

def _first(x: Maybe[_coconut_typevar_A_0], y: Maybe[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #85 (line in Coconut source)
    return x if (isinstance)(x, Just) else y  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #85 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_CustomAttr(_coconut.data_ops, _coconut.NamedTuple("CustomAttr", [("customFg", 'Maybe[MaybeDefault[Color]]'), ("customBg", 'Maybe[MaybeDefault[Color]]'), ("customStyle", 'Maybe[Style]')])):  #88 (line in Coconut source)
        pass  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _coconut_data_fields_CustomAttr = _coconut.NamedTuple("CustomAttr", [("customFg", 'Maybe[MaybeDefault[Color]]'), ("customBg", 'Maybe[MaybeDefault[Color]]'), ("customStyle", 'Maybe[Style]')])  #88 (line in Coconut source)
class CustomAttr(_coconut_data_fields_CustomAttr):  #88 (line in Coconut source)
    """
    data CustomAttr = CustomAttr {customFg, customBg :: Maybe (MaybeDefault Color), customStyle :: Maybe Style}
    -- instance Monoid CustomAttr
    """  #96 (line in Coconut source)

    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('customFg', 'customBg', 'customStyle')  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        customFg: Maybe[MaybeDefault[Color]]  #88 (line in Coconut source)
        customBg: Maybe[MaybeDefault[Color]]  #88 (line in Coconut source)
        customStyle: Maybe[Style]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (customFg, customBg, customStyle,) = _coconut.data_field_getters(3)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    def __new__(cls,  #88 (line in Coconut source)
        customFg: Maybe[MaybeDefault[Color]]=nothing,  #89 (line in Coconut source)
        customBg: Maybe[MaybeDefault[Color]]=nothing,  #90 (line in Coconut source)
        customStyle: Maybe[Style]=nothing):  #91 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (customFg, customBg, customStyle))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #88 (line in Coconut source)
        _field_defaults = {"customFg": __new__.__defaults__[0], "customBg": __new__.__defaults__[1], "customStyle": __new__.__defaults__[2]}  #88 (line in Coconut source)

    @staticmethod  #98 (line in Coconut source)
    def __mempty__() -> CustomAttr:  #99 (line in Coconut source)
        return CustomAttr()  #99 (line in Coconut source)


    def __mappend__(self, other: CustomAttr) -> CustomAttr:  #101 (line in Coconut source)
        return CustomAttr(  #102 (line in Coconut source)
            _first(self.customFg, other.customFg),  #103 (line in Coconut source)
            _first(self.customBg, other.customBg),  #104 (line in Coconut source)
            _first(self.customStyle, other.customStyle))  #105 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __add__(self, other: CustomAttr) -> CustomAttr:  #108 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('customFg', 'customBg', 'customStyle'))  #108 (line in Coconut source)

class Theme(_coconut.NamedTuple("Theme", [("themeDefaultAttr", 'Attr'), ("themeDefaultMapping", 'T.Any'), ("themeCustomDefaultAttr", 'Maybe[CustomAttr]'), ("themeCustomMapping", 'T.Any')])):  #111 (line in Coconut source)
    """
    data Theme = Theme {themeDefaultAttr :: Attr, themeDefaultMapping :: Map AttrName Attr,
        themeCustomDefaultAttr :: Maybe CustomAttr, themeCustomMapping :: Map AttrName CustomAttr}
    """  #120 (line in Coconut source)


    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('themeDefaultAttr', 'themeDefaultMapping', 'themeCustomDefaultAttr', 'themeCustomMapping')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        themeDefaultAttr: Attr  #111 (line in Coconut source)
        themeDefaultMapping: T.Any  #111 (line in Coconut source)
        themeCustomDefaultAttr: Maybe[CustomAttr]  #111 (line in Coconut source)
        themeCustomMapping: T.Any  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (themeDefaultAttr, themeDefaultMapping, themeCustomDefaultAttr, themeCustomMapping,) = _coconut.data_field_getters(4)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    def __new__(cls,  #111 (line in Coconut source)
        themeDefaultAttr: Attr,  #112 (line in Coconut source)
        themeDefaultMapping: T.Any,  #113 (line in Coconut source)
        themeCustomDefaultAttr: Maybe[CustomAttr]=nothing,  #114 (line in Coconut source)
        themeCustomMapping: T.Any=frozendict()):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (themeDefaultAttr, themeDefaultMapping, themeCustomDefaultAttr, themeCustomMapping))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #111 (line in Coconut source)
        _field_defaults = {"themeCustomDefaultAttr": __new__.__defaults__[0], "themeCustomMapping": __new__.__defaults__[1]}  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('themeDefaultAttr', 'themeDefaultMapping', 'themeCustomDefaultAttr', 'themeCustomMapping'))  #111 (line in Coconut source)

class ThemeDocumentation(_coconut.NamedTuple("ThemeDocumentation", [("themeDescriptions", 'T.Any')])):  #123 (line in Coconut source)
    """newtype ThemeDocumentation = ThemeDocumentation {themeDescriptions :: Map AttrName Text}"""  #124 (line in Coconut source)


    #: customFgL, customBgL, customStyleL :: Lens' CustomAttr
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('themeDescriptions',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        themeDescriptions: T.Any  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (themeDescriptions,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('themeDescriptions',))  #123 (line in Coconut source)

customFgL = field("customFg")  #128 (line in Coconut source)
customBgL = field("customBg")  #129 (line in Coconut source)
customStyleL = field("customStyle")  #130 (line in Coconut source)

#: themeDefaultAttrL, themeDefaultMappingL, themeCustomDefaultAttrL, themeCustomMappingL :: Lens' Theme
themeDefaultAttrL = field("themeDefaultAttr")  #133 (line in Coconut source)
themeDefaultMappingL = field("themeDefaultMapping")  #134 (line in Coconut source)
themeCustomDefaultAttrL = field("themeCustomDefaultAttr")  #135 (line in Coconut source)
themeCustomMappingL = field("themeCustomMapping")  #136 (line in Coconut source)

#: themeDescriptionsL :: Lens' ThemeDocumentation (Map AttrName Text)
themeDescriptionsL = field("themeDescriptions")  #139 (line in Coconut source)


def newTheme(default: Attr, mapping: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]) -> Theme:  #142 (line in Coconut source)
    """newTheme :: Attr -> [(AttrName, Attr)] -> Theme"""  #143 (line in Coconut source)
    return Theme(default, frozendict(mapping))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTheme)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def themeToAttrMap(theme: Theme) -> AttrMap:  #147 (line in Coconut source)
    """themeToAttrMap :: Theme -> AttrMap"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(attrMap)(maybe(theme.themeDefaultAttr, _coconut_partial(_customized, theme.themeDefaultAttr), theme.themeCustomDefaultAttr), [  #149 (line in Coconut source)
        (name, _customized(attr, theme.themeCustomMapping.get(name, CustomAttr())))  #150 (line in Coconut source)
        for name, attr in theme.themeDefaultMapping.items()])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(themeToAttrMap)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _customized(attr: Attr, custom: CustomAttr) -> Attr:  #155 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(  #155 (line in Coconut source)
        attrForeColor=fromMaybe(attr.attrForeColor, custom.customFg),  #156 (line in Coconut source)
        attrBackColor=fromMaybe(attr.attrBackColor, custom.customBg),  #157 (line in Coconut source)
        attrStyle=maybe(attr.attrStyle, SetTo, custom.customStyle))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_customized)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def applyCustomizations(  #162 (line in Coconut source)
    default: Maybe[CustomAttr],  #163 (line in Coconut source)
    custom: _coconut.typing.Callable[[AttrName], Maybe[CustomAttr]],  #164 (line in Coconut source)
    theme: Theme  #165 (line in Coconut source)
    ) -> Theme:  #166 (line in Coconut source)
    """applyCustomizations :: Maybe CustomAttr -> (AttrName -> Maybe CustomAttr) -> Theme -> Theme"""  #167 (line in Coconut source)
    return _coconut_tail_call_of(theme._replace)(themeCustomDefaultAttr=default, themeCustomMapping=frozendict(  #168 (line in Coconut source)
        ((name, found.x)  #169 (line in Coconut source)
        for name in theme.themeDefaultMapping  #170 (line in Coconut source)
        for found in [custom(name),] if  #171 (line in Coconut source)
        (isinstance)(found, Just))))  #172 (line in Coconut source)


# Files:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCustomizations)  #162 (line in Coconut source)


_COLORS: T.Tuple[(_coconut.typing.Tuple[Color, str]), ...] = (  #178 (line in Coconut source)
    (black, "black"),  #179 (line in Coconut source)
    (red, "red"),  #180 (line in Coconut source)
    (green, "green"),  #181 (line in Coconut source)
    (yellow, "yellow"),  #182 (line in Coconut source)
    (blue, "blue"),  #183 (line in Coconut source)
    (magenta, "magenta"),  #184 (line in Coconut source)
    (cyan, "cyan"),  #185 (line in Coconut source)
    (white, "white"),  #186 (line in Coconut source)
    (brightBlack, "brightBlack"),  #187 (line in Coconut source)
    (brightRed, "brightRed"),  #188 (line in Coconut source)
    (brightGreen, "brightGreen"),  #189 (line in Coconut source)
    (brightYellow, "brightYellow"),  #190 (line in Coconut source)
    (brightBlue, "brightBlue"),  #191 (line in Coconut source)
    (brightMagenta, "brightMagenta"),  #192 (line in Coconut source)
    (brightCyan, "brightCyan"),  #193 (line in Coconut source)
    (brightWhite, "brightWhite"))  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)

_STYLES: T.Tuple[(_coconut.typing.Tuple[str, Style]), ...] = (  #197 (line in Coconut source)
    ("standout", standout), ("underline", underline), ("strikethrough", strikethrough),  #198 (line in Coconut source)
    ("reverseVideo", reverseVideo),  #199 (line in Coconut source)
    ("blink", blink),  #200 (line in Coconut source)
    ("dim", dim),  #201 (line in Coconut source)
    ("bold", bold),  #202 (line in Coconut source)
    ("italic", italic))  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _parse_color(text: str) -> Either[str, MaybeDefault[Color]]:  #207 (line in Coconut source)
    name = text.strip().lower()  #208 (line in Coconut source)
    _coconut_case_match_to_0 = name  #209 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #210 (line in Coconut source)
    if _coconut_case_match_to_0 == "default":  #210 (line in Coconut source)
        _coconut_case_match_check_0 = True  #210 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Default())  #211 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut.unmatched  #212 (line in Coconut source)
            digits = _coconut.unmatched  #212 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.str)) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0.startswith("#")):  #212 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[1:]  #212 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_match_temp_0  #212 (line in Coconut source)
            _coconut_case_match_check_0 = True  #212 (line in Coconut source)
        if _coconut_case_match_check_0:  #212 (line in Coconut source)
            digits = _coconut_match_set_name_digits  #212 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(digits) == 6 and all(  #212 (line in Coconut source)
            (c in "0123456789abcdef" for c in digits))):  #213 (line in Coconut source)
            _coconut_case_match_check_0 = False  #212 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                assert len(digits) == 6 and all(  #212 (line in Coconut source)
                    (c in "0123456789abcdef" for c in digits))  #213 (line in Coconut source)
            return _coconut_tail_call_of(Right)(SetTo(rgbColor(*bytes.fromhex(digits))))  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            assert name not in ("default",)  #216 (line in Coconut source)
        found = [color for color, other in _COLORS if other.lower() == name]  #217 (line in Coconut source)
        if found:  #218 (line in Coconut source)
            return _coconut_tail_call_of(Right)(SetTo(found[0]))  #218 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f'Invalid color: "{name}"')  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_color)  #207 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _parse_style(text: str) -> Either[str, Style]:  #221 (line in Coconut source)
    """One, or several between brackets."""  #222 (line in Coconut source)
    name = text.strip().lower()  #223 (line in Coconut source)
    if name.startswith("[") and name.endswith("]"):  #224 (line in Coconut source)
        parsed: Either[str, T.List[Style]] = traverse(_one_style, [  #225 (line in Coconut source)
            part.strip() for part in name[1:-1].split(",") if part.strip()])  #226 (line in Coconut source)
        return _coconut_tail_call_of(parsed.__fmap__)(lambda styles: reduce((_coconut.operator.or_), styles, 0))  #228 (line in Coconut source)
    return _coconut_tail_call_of(_one_style)(name)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_style)  #221 (line in Coconut source)


def _one_style(name: str) -> Either[str, Style]:  #232 (line in Coconut source)
    return next(  #232 (line in Coconut source)
        (Right(style) for other, style in _STYLES if other.lower() == name),  #233 (line in Coconut source)
        Left(f'Invalid style: "{name}"'))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_style)  #232 (line in Coconut source)


@do  #238 (line in Coconut source)
@_coconut_lazy_annotated  #239 (line in Coconut source)
async def _custom_attr(name: str) -> SectionParser[Maybe[CustomAttr]]:  #239 (line in Coconut source)
    foreground = await fieldMbOf(name + ".fg", _parse_color)  #240 (line in Coconut source)
    background = await fieldMbOf(name + ".bg", _parse_color)  #241 (line in Coconut source)
    style = await fieldMbOf(name + ".style", _parse_style)  #242 (line in Coconut source)
    custom = CustomAttr(foreground, background, style)  #243 (line in Coconut source)
    return pure(nothing if custom == CustomAttr() else Just(custom))  #244 (line in Coconut source)



def _field_name(name: AttrName) -> str:  #247 (line in Coconut source)
    return ".".join(attrNameComponents(name))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_name)  #247 (line in Coconut source)


@do  #250 (line in Coconut source)
@_coconut_lazy_annotated  #251 (line in Coconut source)
async def _theme(theme: Theme) -> IniParser[Theme]:  #251 (line in Coconut source)
    names = list(theme.themeDefaultMapping)  #252 (line in Coconut source)
    default = await sectionMb("default", _custom_attr("default"))  #253 (line in Coconut source)
    others = await sectionMb(  #254 (line in Coconut source)
        "other", mapM(lambda name: _custom_attr(_field_name(name)), names))  #255 (line in Coconut source)
    found = dict(zip(names, fromMaybe([], others)))  #257 (line in Coconut source)
    return pure(  #258 (line in Coconut source)
        applyCustomizations(  #259 (line in Coconut source)
            fromMaybe(nothing, default), lambda name: found.get(name, nothing), theme))  #260 (line in Coconut source)



@_coconut_tco  #265 (line in Coconut source)
def loadCustomizations(path: str, theme: Theme) -> IO[Either[str, Theme]]:  #265 (line in Coconut source)
    """loadCustomizations :: FilePath -> Theme -> IO (Either String Theme)"""  #266 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(lambda text: parseIniFile(text, _theme(theme)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadCustomizations)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _show_color(color: MaybeDefault[Color]) -> str:  #270 (line in Coconut source)
    _coconut_case_match_to_1 = color  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_sentinel  #272 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #272 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #272 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Default if TYPE_CHECKING or _coconut_type(Default) is _coconut_type else _coconut_checkable(Default)):  #272 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Default, 'Default', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #272 (line in Coconut source)
            _coconut_case_match_check_1 = True  #272 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #272 (line in Coconut source)
        return "default"  #272 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #273 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, KeepCurrent if TYPE_CHECKING or _coconut_type(KeepCurrent) is _coconut_type else _coconut_checkable(KeepCurrent)):  #273 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, KeepCurrent, 'KeepCurrent', 0)  # type: _coconut_matched_fields  #273 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #273 (line in Coconut source)
                _coconut_case_match_check_1 = True  #273 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #273 (line in Coconut source)
            return _coconut_tail_call_of(error)("a theme's file can't have KeepCurrent")  #273 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #274 (line in Coconut source)
        if not TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))  #274 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #274 (line in Coconut source)
                _coconut_match_set_name_code = _coconut.unmatched  #274 (line in Coconut source)
                code = _coconut.unmatched  #274 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #274 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #274 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_1[0]  #274 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Color240 if TYPE_CHECKING or _coconut_type(Color240) is _coconut_type else _coconut_checkable(Color240)):  #274 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #274 (line in Coconut source)
                            _coconut_match_set_name_code = _coconut_match_temp_5[0]  #274 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_case_match_check_1:  #274 (line in Coconut source)
                code = _coconut_match_set_name_code  #274 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #274 (line in Coconut source)
            return _coconut_tail_call_of(_hex)(fromMaybe((0, 0, 0), color240CodeToRGB(code)))  #274 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #275 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #275 (line in Coconut source)
                _coconut_match_set_name_g = _coconut.unmatched  #275 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #275 (line in Coconut source)
                r = _coconut.unmatched  #275 (line in Coconut source)
                g = _coconut.unmatched  #275 (line in Coconut source)
                b = _coconut.unmatched  #275 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #275 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #275 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #275 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #275 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, RGBColor if TYPE_CHECKING or _coconut_type(RGBColor) is _coconut_type else _coconut_checkable(RGBColor)):  #275 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #275 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_8[0]  #275 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_8[1]  #275 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[2]  #275 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_case_match_check_1:  #275 (line in Coconut source)
                r = _coconut_match_set_name_r  #275 (line in Coconut source)
                g = _coconut_match_set_name_g  #275 (line in Coconut source)
                b = _coconut_match_set_name_b  #275 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #275 (line in Coconut source)
            return _coconut_tail_call_of(_hex)((r, g, b))  #275 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #277 (line in Coconut source)
                assert not _coconut.isinstance(color, (_coconut.unhandled_data_type(Default, 0)[0] or Default, _coconut.unhandled_data_type(KeepCurrent, 0)[0] or KeepCurrent))  #277 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #276 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, SetTo, 'SetTo', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #276 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #276 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #276 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ISOColor if TYPE_CHECKING or _coconut_type(ISOColor) is _coconut_type else _coconut_checkable(ISOColor)):  #276 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #276 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                assert _coconut.isinstance(color, SetTo)  #277 (line in Coconut source)
            return next(  #276 (line in Coconut source)
                (name for other, name in _COLORS if color == SetTo(other)))  #277 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #271 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Default, 0)[0] or Default) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(KeepCurrent, 0)[0] or KeepCurrent):  #271 (line in Coconut source)
                _coconut.match_already_handled()  #271 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(SetTo, 1)[0] or SetTo):  #271 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #271 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetTo)(_coconut_case_match_to_1))[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Color240, 1)[0] or Color240) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor):  #271 (line in Coconut source)
                    _coconut.match_already_handled()  #271 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #271 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #271 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #271 (line in Coconut source)

    raise _coconut_MatchError('match color:', _coconut_case_match_to_1)  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_color)  #270 (line in Coconut source)


def _hex(rgb: (_coconut.typing.Tuple[int, int, int])) -> str:  #281 (line in Coconut source)
    return "#" + bytes(rgb).hex()  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex)  #281 (line in Coconut source)


def _show_style(style: Style) -> str:  #284 (line in Coconut source)
    _coconut_where_names_0 = [name for name, value in _STYLES if value & style]  #286 (line in Coconut source)


    return _coconut_where_names_0[0] if len(_coconut_where_names_0) == 1 else f"[{', '.join(_coconut_where_names_0)}]"  #285 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_style)  #284 (line in Coconut source)


def _show_attr(name: str, custom: CustomAttr) -> T.List[str]:  #289 (line in Coconut source)
    return [f"{name}.{part} = {shown.x}"  #290 (line in Coconut source)
        for part, shown in [  #291 (line in Coconut source)
            ("fg", custom.customFg.__fmap__(_show_color)),  #292 (line in Coconut source)
            ("bg", custom.customBg.__fmap__(_show_color)),  #293 (line in Coconut source)
            ("style", custom.customStyle.__fmap__(_show_style))] if  #294 (line in Coconut source)
        (isinstance)(shown, Just)]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_attr)  #289 (line in Coconut source)


def _show_section(name: str, lines: T.List[str]) -> str:  #300 (line in Coconut source)
    return (f"[{name}]\n" + "".join([f"{x}\n" for x in lines]) if lines else "")  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_section)  #300 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def saveCustomizations(path: str, theme: Theme) -> IO[Unit]:  #305 (line in Coconut source)
    """saveCustomizations :: FilePath -> Theme -> IO () -- only what isn't the default"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _show_section(  #307 (line in Coconut source)
        "default", maybe([], _coconut_partial(_show_attr, "default"), theme.themeCustomDefaultAttr)  #308 (line in Coconut source)
        ) + _show_section("other", [  #309 (line in Coconut source)
        line  #310 (line in Coconut source)
        for name in theme.themeDefaultMapping  #311 (line in Coconut source)
        if name in theme.themeCustomMapping  #312 (line in Coconut source)
        for line in _show_attr(_field_name(name), theme.themeCustomMapping[name])]))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveCustomizations)  #305 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def saveTheme(path: str, theme: Theme) -> IO[Unit]:  #317 (line in Coconut source)
    """saveTheme :: FilePath -> Theme -> IO () -- all of it"""  #318 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _show_section(  #319 (line in Coconut source)
        "default",  #320 (line in Coconut source)
        _show_attr(  #321 (line in Coconut source)
            "default",  #322 (line in Coconut source)
            fromMaybe(_as_custom(theme.themeDefaultAttr), theme.themeCustomDefaultAttr))  #323 (line in Coconut source)
        ) + _show_section("other", [  #325 (line in Coconut source)
        line  #326 (line in Coconut source)
        for name, attr in theme.themeDefaultMapping.items()  #327 (line in Coconut source)
        for line in _show_attr(  #328 (line in Coconut source)
            _field_name(name), theme.themeCustomMapping.get(name, _as_custom(attr)))]))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTheme)  #317 (line in Coconut source)


def _as_custom(attr: Attr) -> CustomAttr:  #334 (line in Coconut source)
    return CustomAttr(  #334 (line in Coconut source)
        Just(attr.attrForeColor),  #335 (line in Coconut source)
        Just(attr.attrBackColor),  #336 (line in Coconut source)
        Just(attr.attrStyle.value) if (isinstance)(attr.attrStyle, SetTo) else nothing)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_custom)  #334 (line in Coconut source)


__all__ = [  #341 (line in Coconut source)
    "CustomAttr",  #342 (line in Coconut source)
    "Theme",  #343 (line in Coconut source)
    "ThemeDocumentation",  #344 (line in Coconut source)
    "customFgL",  #345 (line in Coconut source)
    "customBgL",  #346 (line in Coconut source)
    "customStyleL",  #347 (line in Coconut source)
    "themeDefaultAttrL",  #348 (line in Coconut source)
    "themeDefaultMappingL",  #349 (line in Coconut source)
    "themeCustomDefaultAttrL",  #350 (line in Coconut source)
    "themeCustomMappingL",  #351 (line in Coconut source)
    "themeDescriptionsL",  #352 (line in Coconut source)
    "newTheme",  #353 (line in Coconut source)
    "themeToAttrMap",  #354 (line in Coconut source)
    "applyCustomizations",  #355 (line in Coconut source)
    "loadCustomizations",  #356 (line in Coconut source)
    "saveCustomizations",  #357 (line in Coconut source)
    "saveTheme"]  #358 (line in Coconut source)
