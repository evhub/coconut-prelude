#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4330937d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Colour/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Colour (the colour package): colours that blend as light does.

    from prelude.Data.Colour.Names import lime, red
    from prelude.Data.Colour.SRGB import sRGB24show

    sRGB24show(blend(0.5, lime, red))      # "#bcbc00", and not a murky "#808000"
    sRGB24show(red `withOpacity` 0.5 `over` white)

Data.Colour.SRGB converts them to and from what screens and other libraries
use, and Data.Colour.Names has the names of SVG and CSS.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)


class Colour(_coconut.NamedTuple("Colour", [("red", 'float'), ("green", 'float'), ("blue", 'float')])):  #17 (line in Coconut source)
    """
    data Colour a
    -- how much of each of red, green, and blue light there is, from 0 to 1,
    --  which isn't what sRGB's numbers are; (<>) adds the light, which can
    --  give more than there can be on a screen
    """  #23 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        red: float  #17 (line in Coconut source)
        green: float  #17 (line in Coconut source)
        blue: float  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __mempty__() -> Colour:  #25 (line in Coconut source)
        return black  #25 (line in Coconut source)


    def __mappend__(self, other: Colour) -> Colour:  #27 (line in Coconut source)
        return Colour(self.red + other.red, self.green + other.green, self.blue + other.blue)  #28 (line in Coconut source)


    def __darken__(self, s: float) -> Colour:  #30 (line in Coconut source)
        return Colour(  #30 (line in Coconut source)
            s * self.red, s * self.green, s * self.blue)  #31 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __under__(self, top: AlphaColour) -> Colour:  #34 (line in Coconut source)
        return _coconut_tail_call_of(top.premultiplied.__mappend__)(self.__darken__(1 - top.alpha))  #35 (line in Coconut source)


    #: black :: Colour a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #35 (line in Coconut source)

black = Colour(0.0, 0.0, 0.0)  #39 (line in Coconut source)


class AlphaColour(_coconut.NamedTuple("AlphaColour", [("premultiplied", 'Colour'), ("alpha", 'float')])):  #42 (line in Coconut source)
    """
    data AlphaColour a
    -- a colour that's partly transparent; (<>) puts one over another
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('premultiplied', 'alpha')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        premultiplied: Colour  #42 (line in Coconut source)
        alpha: float  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (premultiplied, alpha,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @staticmethod  #47 (line in Coconut source)
    def __mempty__() -> AlphaColour:  #48 (line in Coconut source)
        return transparent  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __mappend__(self, other: AlphaColour) -> AlphaColour:  #50 (line in Coconut source)
        return _coconut_tail_call_of(other.__under__)(self)  #50 (line in Coconut source)


    def __darken__(self, s: float) -> AlphaColour:  #52 (line in Coconut source)
        return AlphaColour(  #52 (line in Coconut source)
            self.premultiplied.__darken__(s), self.alpha)  #53 (line in Coconut source)


    def __under__(self, top: AlphaColour) -> AlphaColour:  #56 (line in Coconut source)
        return AlphaColour(  #57 (line in Coconut source)
            self.premultiplied.__under__(top), top.alpha + (1 - top.alpha) * self.alpha)  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('premultiplied', 'alpha'))  #57 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    AnyColour = _coconut.TypeAliasType("AnyColour", '_coconut.typing.Union[Colour, AlphaColour]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    AnyColour = _coconut_type_alias('AnyColour', '_coconut.typing.Union[Colour, AlphaColour]', _coconut.globals())  #62 (line in Coconut source)


#: transparent :: AlphaColour a
transparent = AlphaColour(black, 0.0)  #65 (line in Coconut source)

#: alphaChannel :: AlphaColour a -> a
#: -- how opaque a colour is, from 0 to 1
alphaChannel = ((lambda _coconut_obj: _coconut_obj.alpha) if TYPE_CHECKING else _coconut.operator.attrgetter("alpha"))  #69 (line in Coconut source)


def opaque(c: Colour) -> AlphaColour:  #72 (line in Coconut source)
    """
    opaque :: Colour a -> AlphaColour a
    """  #75 (line in Coconut source)
    return AlphaColour(c, 1.0)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opaque)  #72 (line in Coconut source)


def withOpacity(c: Colour, opacity: float) -> AlphaColour:  #79 (line in Coconut source)
    """
    withOpacity :: Colour a -> a -> AlphaColour a
    """  #82 (line in Coconut source)
    return AlphaColour(darken(opacity, c), opacity)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withOpacity)  #79 (line in Coconut source)


def dissolve(opacity: float, c: AlphaColour) -> AlphaColour:  #86 (line in Coconut source)
    """
    dissolve :: a -> AlphaColour a -> AlphaColour a
    -- c with its opacity multiplied by opacity
    """  #90 (line in Coconut source)
    return AlphaColour(darken(opacity, c.premultiplied), opacity * c.alpha)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dissolve)  #86 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='AnyColour', infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def darken(s: float, c: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #94 (line in Coconut source)
    """
    darken :: ColourOps f => a -> f a -> f a
    -- blended with black, so that s of c is left
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(c.__darken__)(s)  # type: ignore  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(darken)  #94 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", bound='AnyColour', infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def over(top: AlphaColour, c: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #102 (line in Coconut source)
    """
    over :: ColourOps f => AlphaColour a -> f a -> f a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(c.__under__)(top)  # type: ignore  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #102 (line in Coconut source)


def atop(top: AlphaColour, c: AlphaColour) -> AlphaColour:  #109 (line in Coconut source)
    """
    atop :: AlphaColour a -> AlphaColour a -> AlphaColour a
    -- like over, but only where there's any of c
    """  #113 (line in Coconut source)
    return AlphaColour(  #114 (line in Coconut source)
        darken(c.alpha, top.premultiplied).__mappend__(  #115 (line in Coconut source)
            darken(1 - top.alpha, c.premultiplied)),  #116 (line in Coconut source)
        c.alpha)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atop)  #109 (line in Coconut source)


_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", bound='AnyColour', infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def blend(weight: float, x: _coconut_typevar_C_2, y: _coconut_typevar_C_2) -> _coconut_typevar_C_2:  #122 (line in Coconut source)
    """
    blend :: AffineSpace f => a -> f a -> f a -> f a
    -- blend(0.4, x, y) is 0.4 of x and 0.6 of y
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(affineCombo)([(weight, x),], y)  # type: ignore  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blend)  #122 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut.typing.overload  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def affineCombo(weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, Colour])], rest: Colour) -> Colour:  #130 (line in Coconut source)
        """
    affineCombo :: AffineSpace f => [(a, f a)] -> f a -> f a
    -- each colour as much as its weight, and the rest of the last one
    """  #130 (line in Coconut source)

        if _coconut.isinstance(rest, Colour):  #137 (line in Coconut source)
            _coconut_case_rest_0 = rest  #137 (line in Coconut source)
            return _sum(  #137 (line in Coconut source)
                (darken(w, c) for w, c in _with_rest(weighted, _coconut_case_rest_0)))  #138 (line in Coconut source)
        raise _coconut.NotImplementedError  #140 (line in Coconut source)
    @_coconut.typing.overload  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def affineCombo(weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, AlphaColour])], rest: AlphaColour) -> AlphaColour:  #130 (line in Coconut source)
        """
    affineCombo :: AffineSpace f => [(a, f a)] -> f a -> f a
    -- each colour as much as its weight, and the rest of the last one
    """  #130 (line in Coconut source)

        if _coconut.isinstance(rest, Colour):  #137 (line in Coconut source)
            raise _coconut.NotImplementedError  #137 (line in Coconut source)
        parts = [dissolve(w, c) for w, c in _with_rest(weighted, rest)]  #141 (line in Coconut source)
        return AlphaColour(  #142 (line in Coconut source)
            _sum((c.premultiplied for c in parts)), sum((c.alpha for c in parts)))  #143 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def affineCombo(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    affineCombo :: AffineSpace f => [(a, f a)] -> f a -> f a
    -- each colour as much as its weight, and the rest of the last one
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 weighted, rest')  #130 (line in Coconut source)
    def affineCombo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    affineCombo :: AffineSpace f => [(a, f a)] -> f a -> f a
    -- each colour as much as its weight, and the rest of the last one
    """  #130 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("weighted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("weighted")  #137 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #137 (line in Coconut source)
                _coconut_match_set_name_weighted = _coconut_match_temp_0  #137 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Colour):  #137 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                weighted = _coconut_match_set_name_weighted  #137 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #137 (line in Coconut source)

                return _coconut_tail_call_of(_sum)(  #137 (line in Coconut source)
                    (darken(w, c) for w, c in _with_rest(weighted, rest)))  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("weighted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("weighted")  #140 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #140 (line in Coconut source)
                _coconut_match_set_name_weighted = _coconut_match_temp_2  #140 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_3  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                weighted = _coconut_match_set_name_weighted  #140 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #140 (line in Coconut source)

                parts = [dissolve(w, c) for w, c in _with_rest(weighted, rest)]  #141 (line in Coconut source)
                return AlphaColour(  #142 (line in Coconut source)
                    _sum((c.premultiplied for c in parts)), sum((c.alpha for c in parts)))  #143 (line in Coconut source)



        if _coconut_match_check_0 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def affineCombo', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




def _with_rest(weighted: T.Any, rest: T.Any) -> T.List[T.Any]:  #147 (line in Coconut source)
    return [(1 - sum((w for w, _ in weighted)), rest), *weighted]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_rest)  #147 (line in Coconut source)


def _sum(cs: _coconut.typing.Iterable[Colour]) -> Colour:  #152 (line in Coconut source)
    return reduce(lambda x, y: x.__mappend__(y), cs, black)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum)  #152 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "AnyColour",  #156 (line in Coconut source)
    "Colour",  #157 (line in Coconut source)
    "black",  #158 (line in Coconut source)
    "AlphaColour",  #159 (line in Coconut source)
    "transparent",  #160 (line in Coconut source)
    "alphaChannel",  #161 (line in Coconut source)
    "opaque",  #162 (line in Coconut source)
    "withOpacity",  #163 (line in Coconut source)
    "dissolve",  #164 (line in Coconut source)
    "darken",  #165 (line in Coconut source)
    "over",  #166 (line in Coconut source)
    "atop",  #167 (line in Coconut source)
    "blend",  #168 (line in Coconut source)
    "affineCombo"]  #169 (line in Coconut source)
