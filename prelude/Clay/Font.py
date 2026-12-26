#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae3a7ea7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Font.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Font (from the clay package): fonts.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.Clay.Color import Colored  #5 (line in Coconut source)
from prelude.Clay.Property import Literal  #6 (line in Coconut source)
from prelude.Clay.Property import merge  #6 (line in Coconut source)
from prelude.Clay.Property import noCommas  #6 (line in Coconut source)
from prelude.Clay.Property import plain  #6 (line in Coconut source)
from prelude.Clay.Property import value  #6 (line in Coconut source)
from prelude.Clay.Property import Value  #6 (line in Coconut source)
from prelude.Clay.Size import _length  #7 (line in Coconut source)
from prelude.Clay.Size import Length  #7 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #8 (line in Coconut source)

#: fontColor :: Color -> Css
fontColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "color")  #11 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #11 (line in Coconut source)

#: color :: Color -> Css
color: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "color")  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)


class GenericFontFamily(Value):  #17 (line in Coconut source)
    """
    newtype GenericFontFamily = GenericFontFamily Value
    -- it can be inherit, auto too
    """  #21 (line in Coconut source)


#: sansSerif, serif, monospace, cursive, fantasy :: GenericFontFamily
sansSerif: GenericFontFamily = GenericFontFamily("sans-serif")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
serif: GenericFontFamily = GenericFontFamily("serif")  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
monospace: GenericFontFamily = GenericFontFamily("monospace")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
cursive: GenericFontFamily = GenericFontFamily("cursive")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
fantasy: GenericFontFamily = GenericFontFamily("fantasy")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)


class FontSize(Value):  #32 (line in Coconut source)
    """
    newtype FontSize = FontSize Value
    -- it can be inherit, auto too
    """  #36 (line in Coconut source)


#: xxSmall, xSmall, small, medium, large, xLarge, xxLarge, smaller, larger :: FontSize
xxSmall: FontSize = FontSize("xx-small")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
xSmall: FontSize = FontSize("x-small")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
small: FontSize = FontSize("small")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
medium: FontSize = FontSize("medium")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
large: FontSize = FontSize("large")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
xLarge: FontSize = FontSize("x-large")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
xxLarge: FontSize = FontSize("xx-large")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
smaller: FontSize = FontSize("smaller")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
larger: FontSize = FontSize("larger")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: fontSize :: Size a -> Css
fontSize: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "font-size"), 0, False))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: fontSizeCustom :: FontSize -> Css
fontSizeCustom: _coconut.typing.Callable[[FontSize], Css] = _coconut_partial(key, "font-size")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


class FontStyle(Value):  #57 (line in Coconut source)
    """
    newtype FontStyle = FontStyle Value
    -- it can be inherit, normal too
    """  #61 (line in Coconut source)


#: italic, oblique :: FontStyle
italic: FontStyle = FontStyle("italic")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
oblique: FontStyle = FontStyle("oblique")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: fontStyle :: FontStyle -> Css
fontStyle: _coconut.typing.Callable[[FontStyle], Css] = _coconut_partial(key, "font-style")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


class FontVariant(Value):  #72 (line in Coconut source)
    """
    newtype FontVariant = FontVariant Value
    -- it can be inherit, normal too
    """  #76 (line in Coconut source)


#: smallCaps :: FontVariant
smallCaps: FontVariant = FontVariant("small-caps")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)

#: fontVariant :: FontVariant -> Css
fontVariant: _coconut.typing.Callable[[FontVariant], Css] = _coconut_partial(key, "font-variant")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


class FontWeight(Value):  #86 (line in Coconut source)
    """
    newtype FontWeight = FontWeight Value
    -- it can be inherit, normal too
    """  #90 (line in Coconut source)


#: bold, bolder, lighter :: FontWeight
bold: FontWeight = FontWeight("bold")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
bolder: FontWeight = FontWeight("bolder")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
lighter: FontWeight = FontWeight("lighter")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: fontWeight :: FontWeight -> Css
fontWeight: _coconut.typing.Callable[[FontWeight], Css] = _coconut_partial(key, "font-weight")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


class NamedFont(Value):  #102 (line in Coconut source)
    """
    newtype NamedFont = NamedFont Value
    """  #105 (line in Coconut source)


#: caption, icon, menu, messageBox, smallCaption, statusBar :: NamedFont
caption: NamedFont = NamedFont("caption")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
icon: NamedFont = NamedFont("icon")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
menu: NamedFont = NamedFont("menu")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
messageBox: NamedFont = NamedFont("message-box")  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
smallCaption: NamedFont = NamedFont("small-caption")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
statusBar: NamedFont = NamedFont("status-bar")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: lineHeight :: Size a -> Css
lineHeight: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "line-height"), 0, False))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


class Optional(_coconut.NamedTuple("Optional", [("weight", '_coconut.typing.Optional[FontWeight]'), ("variant", '_coconut.typing.Optional[FontVariant]'), ("style", '_coconut.typing.Optional[FontStyle]')])):  #120 (line in Coconut source)
    """
    data Optional = Optional (Maybe FontWeight) (Maybe FontVariant) (Maybe FontStyle)
    """  #127 (line in Coconut source)

    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('weight', 'variant', 'style')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        weight: _coconut.typing.Optional[FontWeight]  #120 (line in Coconut source)
        variant: _coconut.typing.Optional[FontVariant]  #120 (line in Coconut source)
        style: _coconut.typing.Optional[FontStyle]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weight, variant, style,) = _coconut.data_field_getters(3)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    def __new__(cls,  #120 (line in Coconut source)
        weight: _coconut.typing.Optional[FontWeight]=None,  #121 (line in Coconut source)
        variant: _coconut.typing.Optional[FontVariant]=None,  #122 (line in Coconut source)
        style: _coconut.typing.Optional[FontStyle]=None):  #123 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (weight, variant, style))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #120 (line in Coconut source)
        _field_defaults = {"weight": __new__.__defaults__[0], "variant": __new__.__defaults__[1], "style": __new__.__defaults__[2]}  #120 (line in Coconut source)

    @_coconut_tco  #129 (line in Coconut source)
    def __value__(self) -> Value:  #129 (line in Coconut source)
        return _coconut_tail_call_of(noCommas)((self.weight, self.variant, self.style))  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weight', 'variant', 'style'))  #129 (line in Coconut source)

class Required(_coconut.NamedTuple("Required", [("size", 'Length'), ("lineHeight", '_coconut.typing.Optional[Length]'), ("families", '_coconut.typing.Sequence[str]'), ("generic", '_coconut.typing.Sequence[GenericFontFamily]')])):  #132 (line in Coconut source)
    """
    data Required a = Required (Size a) (Maybe (Size a)) [Text] [GenericFontFamily]
    """  #140 (line in Coconut source)

    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('size', 'lineHeight', 'families', 'generic')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        size: Length  #132 (line in Coconut source)
        lineHeight: _coconut.typing.Optional[Length]  #132 (line in Coconut source)
        families: _coconut.typing.Sequence[str]  #132 (line in Coconut source)
        generic: _coconut.typing.Sequence[GenericFontFamily]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, lineHeight, families, generic,) = _coconut.data_field_getters(4)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def __value__(self) -> Value:  #142 (line in Coconut source)
        _coconut_case_match_to_0 = self.lineHeight  #142 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #143 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return _coconut_tail_call_of(noCommas)(  #143 (line in Coconut source)
                (_length(self.size), _families(self.families, self.generic)))  #144 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            height = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            try: assert _coconut_case_match_to_0 is not None  #146 (line in Coconut source)
            finally: pass  #146 (line in Coconut source)
        height = _coconut_case_match_to_0  #146 (line in Coconut source)
        return _coconut_tail_call_of(noCommas)((  #146 (line in Coconut source)
            merge(  #147 (line in Coconut source)
                merge(value(_length(self.size)).unValue, "/"),  #148 (line in Coconut source)
                value(_length(height)).unValue),  #149 (line in Coconut source)
            _families(self.families, self.generic)))  #151 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'lineHeight', 'families', 'generic'))  #146 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def _families(names: _coconut.typing.Sequence[str], generic: _coconut.typing.Sequence[GenericFontFamily]) -> Value:  #155 (line in Coconut source)
    return _coconut_tail_call_of(value)([*map(Literal, names), *generic])  #156 (line in Coconut source)


#: font :: Font a => a -> Css
#: -- a Required, an Optional and a Required, or a NamedFont
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_families)  #155 (line in Coconut source)


font: _coconut.typing.Callable[[_coconut.typing.Union[Required, (_coconut.typing.Tuple[Optional, Required]), NamedFont]], Css] = _coconut_partial(key, "font")  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def fontFamily(names: _coconut.typing.Sequence[str], generic: _coconut.typing.Sequence[GenericFontFamily]) -> Css:  #164 (line in Coconut source)
    """
    fontFamily :: [Text] -> [GenericFontFamily] -> Css
    -- the first of these fonts that there is, or one of these kinds
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(key)("font-family", ", ".join(  #169 (line in Coconut source)
        [plain(value(list(xs)).unValue) for xs in (map(Literal, names), generic) if xs]))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFamily)  #164 (line in Coconut source)


def weight(n: int) -> FontWeight:  #174 (line in Coconut source)
    """
    weight :: Integer -> FontWeight
    """  #177 (line in Coconut source)
    return FontWeight(str(n))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weight)  #174 (line in Coconut source)


__all__ = [  #181 (line in Coconut source)
    "fontColor",  #182 (line in Coconut source)
    "color",  #183 (line in Coconut source)
    "sansSerif",  #184 (line in Coconut source)
    "serif",  #185 (line in Coconut source)
    "monospace",  #186 (line in Coconut source)
    "cursive",  #187 (line in Coconut source)
    "fantasy",  #188 (line in Coconut source)
    "xxSmall",  #189 (line in Coconut source)
    "xSmall",  #190 (line in Coconut source)
    "small",  #191 (line in Coconut source)
    "medium",  #192 (line in Coconut source)
    "large",  #193 (line in Coconut source)
    "xLarge",  #194 (line in Coconut source)
    "xxLarge",  #195 (line in Coconut source)
    "smaller",  #196 (line in Coconut source)
    "larger",  #197 (line in Coconut source)
    "fontSize",  #198 (line in Coconut source)
    "fontSizeCustom",  #199 (line in Coconut source)
    "italic",  #200 (line in Coconut source)
    "oblique",  #201 (line in Coconut source)
    "fontStyle",  #202 (line in Coconut source)
    "smallCaps",  #203 (line in Coconut source)
    "fontVariant",  #204 (line in Coconut source)
    "bold",  #205 (line in Coconut source)
    "bolder",  #206 (line in Coconut source)
    "lighter",  #207 (line in Coconut source)
    "fontWeight",  #208 (line in Coconut source)
    "caption",  #209 (line in Coconut source)
    "icon",  #210 (line in Coconut source)
    "menu",  #211 (line in Coconut source)
    "messageBox",  #212 (line in Coconut source)
    "smallCaption",  #213 (line in Coconut source)
    "statusBar",  #214 (line in Coconut source)
    "lineHeight",  #215 (line in Coconut source)
    "font",  #216 (line in Coconut source)
    "GenericFontFamily",  #217 (line in Coconut source)
    "FontSize",  #218 (line in Coconut source)
    "FontStyle",  #219 (line in Coconut source)
    "FontVariant",  #220 (line in Coconut source)
    "FontWeight",  #221 (line in Coconut source)
    "NamedFont",  #222 (line in Coconut source)
    "Optional",  #223 (line in Coconut source)
    "Required",  #224 (line in Coconut source)
    "fontFamily",  #225 (line in Coconut source)
    "weight"]  #226 (line in Coconut source)
