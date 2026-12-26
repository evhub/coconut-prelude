#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa328b835

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Color.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Color (from the clay package): colors. Haskell's c *. n, c +. n, and
c -. n are c * n, c + n, and c - n, which do that to each of red, green, and
blue (from 0 to 255).

Where a color is needed, a str can be given instead, which is what CSS gets:
color("#ff8800"). parse makes a Color of one.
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



import math as _math  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)

from prelude.base.show import show  #13 (line in Coconut source)
from prelude.Clay.Property import Value  #14 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #17 (line in Coconut source)
    """
    data Color = Rgba Integer Integer Integer Float | Hsla Integer Float Float Float
    -- Haskell's Other, for a color that isn't one of these, is a Value here
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rgba], _coconut.typing.Type[Hsla]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('Rgba', 'Hsla')  #17 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def __value__(self: Color) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)
        return _coconut_tail_call_of(Value)(_shown(self))  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __mul__(self: Color, n: int) -> Color:  # pyright: ignore[reportGeneralTypeIssues]  #28 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, (_coconut_complex_partial(_coconut.operator.mul, {1: n}, 2, ())))  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __add__(self: Color, n: int) -> Color:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __sub__(self: Color, n: int) -> Color:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, (_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())))  #32 (line in Coconut source)


    #: a color, or how it's written in CSS

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #17 (line in Coconut source)
class Rgba(_coconut_union_Color, _coconut.NamedTuple("Rgba", [("red", 'int'), ("green", 'int'), ("blue", 'int'), ("alpha", 'float')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue', 'alpha')  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        red: int  #22 (line in Coconut source)
        green: int  #22 (line in Coconut source)
        blue: int  #22 (line in Coconut source)
        alpha: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue, alpha,) = _coconut.data_field_getters(4)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue', 'alpha'))  #22 (line in Coconut source)
class Hsla(_coconut_union_Color, _coconut.NamedTuple("Hsla", [("hue", 'int'), ("saturation", 'float'), ("lightness", 'float'), ("alpha", 'float')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('hue', 'saturation', 'lightness', 'alpha')  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        hue: int  #23 (line in Coconut source)
        saturation: float  #23 (line in Coconut source)
        lightness: float  #23 (line in Coconut source)
        alpha: float  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hue, saturation, lightness, alpha,) = _coconut.data_field_getters(4)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hue', 'saturation', 'lightness', 'alpha'))  #23 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    Color = Rgba | Hsla  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Rgba, Hsla)  #17 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #17 (line in Coconut source)
    Color = _coconut_union_Color  #17 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    Colored = _coconut.TypeAliasType("Colored", '_coconut.typing.Union[Color, Value, str]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Colored = _coconut_type_alias('Colored', '_coconut.typing.Union[Color, Value, str]', _coconut.globals())  #36 (line in Coconut source)



def _alpha(a: float) -> str:  #39 (line in Coconut source)
    return show(float(a))[:6]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alpha)  #39 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    def _shown(c: Color) -> str:  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(c, Rgba) or _coconut.isinstance(c, Hsla):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(c)  #42 (line in Coconut source)
        if _coconut.isinstance(c, Rgba):  #44 (line in Coconut source)
            _coconut_case_r_0 = c.red  #44 (line in Coconut source)
            _coconut_case_g_0 = c.green  #44 (line in Coconut source)
            _coconut_case_b_0 = c.blue  #44 (line in Coconut source)
            _coconut_case_a_0 = c.alpha  #44 (line in Coconut source)
            if _coconut_case_a_0 == 1:  #44 (line in Coconut source)
                return f"#{_coconut_case_r_0:02x}{_coconut_case_g_0:02x}{_coconut_case_b_0:02x}"  #44 (line in Coconut source)
        if _coconut.isinstance(c, Rgba):  #45 (line in Coconut source)
            _coconut_case_r_1 = c.red  #45 (line in Coconut source)
            _coconut_case_g_1 = c.green  #45 (line in Coconut source)
            _coconut_case_b_1 = c.blue  #45 (line in Coconut source)
            _coconut_case_a_1 = c.alpha  #45 (line in Coconut source)
            return f"rgba({_coconut_case_r_1},{_coconut_case_g_1},{_coconut_case_b_1},{_alpha(_coconut_case_a_1)})"  #45 (line in Coconut source)
        if _coconut.isinstance(c, Hsla):  #46 (line in Coconut source)
            _coconut_case_h_0 = c.hue  #46 (line in Coconut source)
            _coconut_case_s_0 = c.saturation  #46 (line in Coconut source)
            _coconut_case_l_0 = c.lightness  #46 (line in Coconut source)
            _coconut_case_a_2 = c.alpha  #46 (line in Coconut source)
            if _coconut_case_a_2 == 1:  #46 (line in Coconut source)
                return f"hsl({_coconut_case_h_0},{_coconut_case_s_0:.4f}%,{_coconut_case_l_0:.4f}%)"  #46 (line in Coconut source)
        if _coconut.isinstance(c, Hsla):  #47 (line in Coconut source)
            _coconut_case_h_1 = c.hue  #47 (line in Coconut source)
            _coconut_case_s_1 = c.saturation  #47 (line in Coconut source)
            _coconut_case_l_1 = c.lightness  #47 (line in Coconut source)
            _coconut_case_a_3 = c.alpha  #47 (line in Coconut source)
            return f"hsla({_coconut_case_h_1},{_coconut_case_s_1:.4f}%,{_coconut_case_l_1:.4f}%,{_alpha(_coconut_case_a_3)})"  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_match_params('1 c', {"c": 'Color', "return": 'str'})  #42 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Rgba):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Rgba and _coconut.len(_coconut_match_temp_0) == 4 else _coconut_match_data_fields(_coconut_match_temp_0, Rgba, 'Rgba', 4)  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1[2]  #44 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1[3]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                r = _coconut_match_set_name_r  #44 (line in Coconut source)
                g = _coconut_match_set_name_g  #44 (line in Coconut source)
                b = _coconut_match_set_name_b  #44 (line in Coconut source)
                a = _coconut_match_set_name_a  #44 (line in Coconut source)
                if a == 1:  #44 (line in Coconut source)

                    return f"#{r:02x}{g:02x}{b:02x}"  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Rgba):  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Rgba and _coconut.len(_coconut_match_temp_2) == 4 else _coconut_match_data_fields(_coconut_match_temp_2, Rgba, 'Rgba', 4)  #45 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_3[1]  #45 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_3[2]  #45 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[3]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                r = _coconut_match_set_name_r  #45 (line in Coconut source)
                g = _coconut_match_set_name_g  #45 (line in Coconut source)
                b = _coconut_match_set_name_b  #45 (line in Coconut source)
                a = _coconut_match_set_name_a  #45 (line in Coconut source)

                return f"rgba({r},{g},{b},{_alpha(a)})"  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Hsla):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Hsla and _coconut.len(_coconut_match_temp_4) == 4 else _coconut_match_data_fields(_coconut_match_temp_4, Hsla, 'Hsla', 4)  #46 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_5[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[1]  #46 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_5[2]  #46 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_5[3]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                h = _coconut_match_set_name_h  #46 (line in Coconut source)
                s = _coconut_match_set_name_s  #46 (line in Coconut source)
                l = _coconut_match_set_name_l  #46 (line in Coconut source)
                a = _coconut_match_set_name_a  #46 (line in Coconut source)
                if a == 1:  #46 (line in Coconut source)

                    return f"hsl({h},{s:.4f}%,{l:.4f}%)"  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Hsla):  #47 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Hsla and _coconut.len(_coconut_match_temp_6) == 4 else _coconut_match_data_fields(_coconut_match_temp_6, Hsla, 'Hsla', 4)  #47 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_7[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[1]  #47 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_7[2]  #47 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[3]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                h = _coconut_match_set_name_h  #47 (line in Coconut source)
                s = _coconut_match_set_name_s  #47 (line in Coconut source)
                l = _coconut_match_set_name_l  #47 (line in Coconut source)
                a = _coconut_match_set_name_a  #47 (line in Coconut source)

                return f"hsla({h},{s:.4f}%,{l:.4f}%,{_alpha(a)})"  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




if TYPE_CHECKING:  #50 (line in Coconut source)
    def _changed(c: Color, func: _coconut.typing.Callable[[int], int]) -> Color:  #50 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #52 (line in Coconut source)
            r = c.red  #52 (line in Coconut source)
            g = c.green  #52 (line in Coconut source)
            b = c.blue  #52 (line in Coconut source)
            a = c.alpha  #52 (line in Coconut source)
            return Rgba(_clamp(func(r)), _clamp(func(g)), _clamp(func(b)), a)  #53 (line in Coconut source)
        return c  #54 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_match_params('0 c, func', {"c": 'Color', "func": '_coconut.typing.Callable[[int], int]', "return": 'Color'})  #50 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Rgba):  #52 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Rgba and _coconut.len(_coconut_match_temp_8) == 4 else _coconut_match_data_fields(_coconut_match_temp_8, Rgba, 'Rgba', 4)  #52 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_9  #52 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_10[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_10[1]  #52 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[2]  #52 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_10[3]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                r = _coconut_match_set_name_r  #52 (line in Coconut source)
                g = _coconut_match_set_name_g  #52 (line in Coconut source)
                b = _coconut_match_set_name_b  #52 (line in Coconut source)
                a = _coconut_match_set_name_a  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)

                return Rgba(_clamp(func(r)), _clamp(func(g)), _clamp(func(b)), a)  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                c = _coconut_match_set_name_c  #54 (line in Coconut source)

                return c  #54 (line in Coconut source)



        if _coconut_match_check_1 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def _clamp(n: int) -> int:  #57 (line in Coconut source)
    return max(min(n, 255), 0)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clamp)  #57 (line in Coconut source)


def rgba(r: int, g: int, b: int, a: float) -> Color:  #60 (line in Coconut source)
    """
    rgba :: Integer -> Integer -> Integer -> Float -> Color
    -- red, green, and blue up to 255, and how opaque it is, up to 1
    """  #64 (line in Coconut source)
    return Rgba(r, g, b, a)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rgba)  #60 (line in Coconut source)


def rgb(r: int, g: int, b: int) -> Color:  #68 (line in Coconut source)
    """
    rgb :: Integer -> Integer -> Integer -> Color
    """  #71 (line in Coconut source)
    return Rgba(r, g, b, 1)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rgb)  #68 (line in Coconut source)


def hsla(h: int, s: float, l: float, a: float) -> Color:  #75 (line in Coconut source)
    """
    hsla :: Integer -> Float -> Float -> Float -> Color
    -- the hue in degrees, and the saturation and lightness in percent
    """  #79 (line in Coconut source)
    return Hsla(h, s, l, a)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsla)  #75 (line in Coconut source)


def hsl(h: int, s: float, l: float) -> Color:  #83 (line in Coconut source)
    """
    hsl :: Integer -> Float -> Float -> Color
    """  #86 (line in Coconut source)
    return Hsla(h, s, l, 1)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsl)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def grayish(n: int) -> Color:  #90 (line in Coconut source)
    """
    grayish :: Integer -> Color
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(rgb)(n, n, n)  #94 (line in Coconut source)


#: transparent :: Color
if not TYPE_CHECKING: _coconut_lazy_annotate_def(grayish)  #90 (line in Coconut source)


transparent: Color = Rgba(0, 0, 0, 0)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    def setR(r: int, c: Color) -> Color:  #101 (line in Coconut source)
        """
    setR :: Integer -> Color -> Color
    """  #101 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #106 (line in Coconut source)
            g = c.green  #106 (line in Coconut source)
            b = c.blue  #106 (line in Coconut source)
            a = c.alpha  #106 (line in Coconut source)
            return Rgba(r, g, b, a)  #106 (line in Coconut source)
        return c  #107 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_match_params('0 r, c', {"r": 'int', "c": 'Color', "return": 'Color'})  #101 (line in Coconut source)
    def setR(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    setR :: Integer -> Color -> Color
    """  #101 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_2:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Rgba):  #106 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Rgba and _coconut.len(_coconut_match_temp_11) == 4 else _coconut_match_data_fields(_coconut_match_temp_11, Rgba, 'Rgba', 4)  #106 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_12[1]  #106 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_12[2]  #106 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_12[3]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                r = _coconut_match_set_name_r  #106 (line in Coconut source)
                g = _coconut_match_set_name_g  #106 (line in Coconut source)
                b = _coconut_match_set_name_b  #106 (line in Coconut source)
                a = _coconut_match_set_name_a  #106 (line in Coconut source)

                return Rgba(r, g, b, a)  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #107 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_13  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                c = _coconut_match_set_name_c  #107 (line in Coconut source)

                return c  #107 (line in Coconut source)



        if _coconut_match_check_2 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setR', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




if TYPE_CHECKING:  #110 (line in Coconut source)
    def setG(g: int, c: Color) -> Color:  #110 (line in Coconut source)
        """
    setG :: Integer -> Color -> Color
    """  #110 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #115 (line in Coconut source)
            r = c.red  #115 (line in Coconut source)
            b = c.blue  #115 (line in Coconut source)
            a = c.alpha  #115 (line in Coconut source)
            return Rgba(r, g, b, a)  #115 (line in Coconut source)
        return c  #116 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_match_params('0 g, c', {"g": 'int', "c": 'Color', "return": 'Color'})  #110 (line in Coconut source)
    def setG(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    setG :: Integer -> Color -> Color
    """  #110 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_3:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("g" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Rgba):  #115 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Rgba and _coconut.len(_coconut_match_temp_14) == 4 else _coconut_match_data_fields(_coconut_match_temp_14, Rgba, 'Rgba', 4)  #115 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_15[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_15[2]  #115 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_15[3]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_3 = True  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                g = _coconut_match_set_name_g  #115 (line in Coconut source)
                r = _coconut_match_set_name_r  #115 (line in Coconut source)
                b = _coconut_match_set_name_b  #115 (line in Coconut source)
                a = _coconut_match_set_name_a  #115 (line in Coconut source)

                return Rgba(r, g, b, a)  #115 (line in Coconut source)

        if not _coconut_match_check_3:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #116 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_16  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                c = _coconut_match_set_name_c  #116 (line in Coconut source)

                return c  #116 (line in Coconut source)



        if _coconut_match_check_3 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setG', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    def setB(b: int, c: Color) -> Color:  #119 (line in Coconut source)
        """
    setB :: Integer -> Color -> Color
    """  #119 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #124 (line in Coconut source)
            r = c.red  #124 (line in Coconut source)
            g = c.green  #124 (line in Coconut source)
            a = c.alpha  #124 (line in Coconut source)
            return Rgba(r, g, b, a)  #124 (line in Coconut source)
        return c  #125 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('0 b, c', {"b": 'int', "c": 'Color', "return": 'Color'})  #119 (line in Coconut source)
    def setB(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    setB :: Integer -> Color -> Color
    """  #119 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_4:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("b" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Rgba):  #124 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Rgba and _coconut.len(_coconut_match_temp_17) == 4 else _coconut_match_data_fields(_coconut_match_temp_17, Rgba, 'Rgba', 4)  #124 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_18[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_18[1]  #124 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_18[3]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_4 = True  #124 (line in Coconut source)
            if _coconut_match_check_4:  #124 (line in Coconut source)
                b = _coconut_match_set_name_b  #124 (line in Coconut source)
                r = _coconut_match_set_name_r  #124 (line in Coconut source)
                g = _coconut_match_set_name_g  #124 (line in Coconut source)
                a = _coconut_match_set_name_a  #124 (line in Coconut source)

                return Rgba(r, g, b, a)  #124 (line in Coconut source)

        if not _coconut_match_check_4:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #125 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_19  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_4 = True  #125 (line in Coconut source)
            if _coconut_match_check_4:  #125 (line in Coconut source)
                c = _coconut_match_set_name_c  #125 (line in Coconut source)

                return c  #125 (line in Coconut source)



        if _coconut_match_check_4 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setB', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #128 (line in Coconut source)
    def setA(a: float, c: Color) -> Color:  #128 (line in Coconut source)
        """
    setA :: Float -> Color -> Color
    """  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(c, Rgba) or _coconut.isinstance(c, Hsla):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(c)  #128 (line in Coconut source)
        if _coconut.isinstance(c, Rgba):  #133 (line in Coconut source)
            r = c.red  #133 (line in Coconut source)
            g = c.green  #133 (line in Coconut source)
            b = c.blue  #133 (line in Coconut source)
            return Rgba(r, g, b, a)  #133 (line in Coconut source)
        if _coconut.isinstance(c, Hsla):  #134 (line in Coconut source)
            h = c.hue  #134 (line in Coconut source)
            s = c.saturation  #134 (line in Coconut source)
            l = c.lightness  #134 (line in Coconut source)
            return Hsla(h, s, l, a)  #134 (line in Coconut source)


        # (Haskell's toRgba and toHsla take saturations and lightnesses up to 1, although
        #  they're shown as percentages, so that lighten and darken only work for an Hsla
        #  that isn't in percent. Here they're always in percent.)


        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_match_params('2 a, c', {"a": 'float', "c": 'Color', "return": 'Color'})  #128 (line in Coconut source)
    def setA(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    setA :: Float -> Color -> Color
    """  #128 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_5:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Rgba):  #133 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Rgba and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, Rgba, 'Rgba', 4)  #133 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_21[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_21[1]  #133 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_21[2]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_5 = True  #133 (line in Coconut source)
            if _coconut_match_check_5:  #133 (line in Coconut source)
                a = _coconut_match_set_name_a  #133 (line in Coconut source)
                r = _coconut_match_set_name_r  #133 (line in Coconut source)
                g = _coconut_match_set_name_g  #133 (line in Coconut source)
                b = _coconut_match_set_name_b  #133 (line in Coconut source)

                return Rgba(r, g, b, a)  #133 (line in Coconut source)

        if not _coconut_match_check_5:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Hsla):  #134 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Hsla and _coconut.len(_coconut_match_temp_22) == 4 else _coconut_match_data_fields(_coconut_match_temp_22, Hsla, 'Hsla', 4)  #134 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_23[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_23[1]  #134 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_23[2]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_5 = True  #134 (line in Coconut source)
            if _coconut_match_check_5:  #134 (line in Coconut source)
                a = _coconut_match_set_name_a  #134 (line in Coconut source)
                h = _coconut_match_set_name_h  #134 (line in Coconut source)
                s = _coconut_match_set_name_s  #134 (line in Coconut source)
                l = _coconut_match_set_name_l  #134 (line in Coconut source)

                return Hsla(h, s, l, a)  #134 (line in Coconut source)








        if _coconut_match_check_5 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setA', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




if TYPE_CHECKING:  #142 (line in Coconut source)
    def toRgba(c: Color) -> Rgba:  #142 (line in Coconut source)
        """
    toRgba :: Color -> Color
    """  #142 (line in Coconut source)

        if _coconut.isinstance(c, Hsla):  #147 (line in Coconut source)
            h = c.hue  #147 (line in Coconut source)
            s = c.saturation  #147 (line in Coconut source)
            l = c.lightness  #147 (line in Coconut source)
            a = c.alpha  #147 (line in Coconut source)
            _coconut_where_hue_0 = h % 360  #150 (line in Coconut source)
            _coconut_where_chroma_0 = s / 100 * (1 - abs(2 * l / 100 - 1))  #151 (line in Coconut source)
            _coconut_where_x_0 = _coconut_where_chroma_0 * (1 - abs(_coconut_where_hue_0 / 60 % 2 - 1))  #152 (line in Coconut source)
            _coconut_where_sextant_0 = [(_coconut_where_chroma_0, _coconut_where_x_0, 0),  #153 (line in Coconut source)
                (_coconut_where_x_0, _coconut_where_chroma_0, 0), (0, _coconut_where_chroma_0, _coconut_where_x_0), (0, _coconut_where_x_0, _coconut_where_chroma_0), (_coconut_where_x_0, 0, _coconut_where_chroma_0), (_coconut_where_chroma_0, 0, _coconut_where_x_0)][  #154 (line in Coconut source)
                _coconut_where_hue_0 // 60]  #156 (line in Coconut source)
            @_coconut_tco  #157 (line in Coconut source)
            def _coconut_where_part_0(y: float) -> int:  #157 (line in Coconut source)
                return _coconut_tail_call_of(_math.trunc)(255 * (y + l / 100 - _coconut_where_chroma_0 / 2) + 1e-9)  #157 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_0, None, lambda: {"float": lambda: float, "int": lambda: int})  #157 (line in Coconut source)


            return Rgba(_coconut_where_part_0(_coconut_where_sextant_0[0]), _coconut_where_part_0(_coconut_where_sextant_0[1]),  #147 (line in Coconut source)
                _coconut_where_part_0(_coconut_where_sextant_0[2]), a)  #148 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #158 (line in Coconut source)
            _coconut_case_c_0 = c  #158 (line in Coconut source)
            return _coconut_case_c_0  #158 (line in Coconut source)


        raise _coconut.NotImplementedError  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'Color', "return": 'Rgba'})  #142 (line in Coconut source)
    def toRgba(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    toRgba :: Color -> Color
    """  #142 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_6:  #147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Hsla):  #147 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Hsla and _coconut.len(_coconut_match_temp_24) == 4 else _coconut_match_data_fields(_coconut_match_temp_24, Hsla, 'Hsla', 4)  #147 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_25[0]  #147 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_25[1]  #147 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_25[2]  #147 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_25[3]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_6 = True  #147 (line in Coconut source)
            if _coconut_match_check_6:  #147 (line in Coconut source)
                h = _coconut_match_set_name_h  #147 (line in Coconut source)
                s = _coconut_match_set_name_s  #147 (line in Coconut source)
                l = _coconut_match_set_name_l  #147 (line in Coconut source)
                a = _coconut_match_set_name_a  #147 (line in Coconut source)

                _coconut_where_hue_0 = h % 360  #150 (line in Coconut source)
                _coconut_where_chroma_0 = s / 100 * (1 - abs(2 * l / 100 - 1))  #151 (line in Coconut source)
                _coconut_where_x_0 = _coconut_where_chroma_0 * (1 - abs(_coconut_where_hue_0 / 60 % 2 - 1))  #152 (line in Coconut source)
                _coconut_where_sextant_0 = [(_coconut_where_chroma_0, _coconut_where_x_0, 0),  #153 (line in Coconut source)
                    (_coconut_where_x_0, _coconut_where_chroma_0, 0), (0, _coconut_where_chroma_0, _coconut_where_x_0), (0, _coconut_where_x_0, _coconut_where_chroma_0), (_coconut_where_x_0, 0, _coconut_where_chroma_0), (_coconut_where_chroma_0, 0, _coconut_where_x_0)][  #154 (line in Coconut source)
                    _coconut_where_hue_0 // 60]  #156 (line in Coconut source)
                @_coconut_tco  #157 (line in Coconut source)
                def _coconut_where_part_0(y: float) -> int:  #157 (line in Coconut source)
                    return _coconut_tail_call_of(_math.trunc)(255 * (y + l / 100 - _coconut_where_chroma_0 / 2) + 1e-9)  #157 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_0, None, lambda: {"float": lambda: float, "int": lambda: int})  #157 (line in Coconut source)


                return Rgba(_coconut_where_part_0(_coconut_where_sextant_0[0]), _coconut_where_part_0(_coconut_where_sextant_0[1]),  #147 (line in Coconut source)
                    _coconut_where_part_0(_coconut_where_sextant_0[2]), a)  #148 (line in Coconut source)


        if not _coconut_match_check_6:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #158 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, Rgba):  #158 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_26  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_6 = True  #158 (line in Coconut source)
            if _coconut_match_check_6:  #158 (line in Coconut source)
                c = _coconut_match_set_name_c  #158 (line in Coconut source)

                return c  #158 (line in Coconut source)



        if _coconut_match_check_6 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRgba', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def toHsla(c: Color) -> Hsla:  #161 (line in Coconut source)
        """
    toHsla :: Color -> Color
    """  #161 (line in Coconut source)

        if _coconut.isinstance(c, Rgba):  #166 (line in Coconut source)
            red = c.red  #166 (line in Coconut source)
            green = c.green  #166 (line in Coconut source)
            blue = c.blue  #166 (line in Coconut source)
            a = c.alpha  #166 (line in Coconut source)
            _coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0 = (red / 255, green / 255, blue / 255)  #169 (line in Coconut source)
            _coconut_where_low_0, _coconut_where_high_0 = (min(_coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0), max(_coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0))  #170 (line in Coconut source)
            _coconut_where_delta_0 = _coconut_where_high_0 - _coconut_where_low_0  #171 (line in Coconut source)
            _coconut_where_l_0 = (_coconut_where_low_0 + _coconut_where_high_0) / 2  #172 (line in Coconut source)
            _coconut_where_s_0 = 0 if _coconut_where_delta_0 == 0 else _coconut_where_delta_0 / (1 - abs(2 * _coconut_where_l_0 - 1))  #173 (line in Coconut source)
            _coconut_where_sextant_1 = (  #174 (line in Coconut source)
                0 if _coconut_where_delta_0 == 0  #175 (line in Coconut source)
                else (_coconut_where_g_0 - _coconut_where_b_0) / _coconut_where_delta_0 % 6 if _coconut_where_r_0 == _coconut_where_high_0 else (_coconut_where_b_0 - _coconut_where_r_0) /  #176 (line in Coconut source)
                _coconut_where_delta_0 + 2 if _coconut_where_g_0 == _coconut_where_high_0 else (_coconut_where_r_0 - _coconut_where_g_0) /  #177 (line in Coconut source)
                _coconut_where_delta_0 + 4)  #178 (line in Coconut source)
            return Hsla(  #166 (line in Coconut source)
                _math.trunc(60 * _coconut_where_sextant_1) % 360, round(100 * _coconut_where_s_0, 1), round(100 * _coconut_where_l_0, 1), a)  #167 (line in Coconut source)

        if _coconut.isinstance(c, Hsla):  #180 (line in Coconut source)
            _coconut_case_c_1 = c  #180 (line in Coconut source)
            return _coconut_case_c_1  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": 'Color', "return": 'Hsla'})  #161 (line in Coconut source)
    def toHsla(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """
    toHsla :: Color -> Color
    """  #161 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_7:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Rgba):  #166 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Rgba and _coconut.len(_coconut_match_temp_27) == 4 else _coconut_match_data_fields(_coconut_match_temp_27, Rgba, 'Rgba', 4)  #166 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_red = _coconut_match_temp_28[0]  #166 (line in Coconut source)
                        _coconut_match_set_name_green = _coconut_match_temp_28[1]  #166 (line in Coconut source)
                        _coconut_match_set_name_blue = _coconut_match_temp_28[2]  #166 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_28[3]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_7 = True  #166 (line in Coconut source)
            if _coconut_match_check_7:  #166 (line in Coconut source)
                red = _coconut_match_set_name_red  #166 (line in Coconut source)
                green = _coconut_match_set_name_green  #166 (line in Coconut source)
                blue = _coconut_match_set_name_blue  #166 (line in Coconut source)
                a = _coconut_match_set_name_a  #166 (line in Coconut source)

                _coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0 = (red / 255, green / 255, blue / 255)  #169 (line in Coconut source)
                _coconut_where_low_0, _coconut_where_high_0 = (min(_coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0), max(_coconut_where_r_0, _coconut_where_g_0, _coconut_where_b_0))  #170 (line in Coconut source)
                _coconut_where_delta_0 = _coconut_where_high_0 - _coconut_where_low_0  #171 (line in Coconut source)
                _coconut_where_l_0 = (_coconut_where_low_0 + _coconut_where_high_0) / 2  #172 (line in Coconut source)
                _coconut_where_s_0 = 0 if _coconut_where_delta_0 == 0 else _coconut_where_delta_0 / (1 - abs(2 * _coconut_where_l_0 - 1))  #173 (line in Coconut source)
                _coconut_where_sextant_1 = (  #174 (line in Coconut source)
                    0 if _coconut_where_delta_0 == 0  #175 (line in Coconut source)
                    else (_coconut_where_g_0 - _coconut_where_b_0) / _coconut_where_delta_0 % 6 if _coconut_where_r_0 == _coconut_where_high_0 else (_coconut_where_b_0 - _coconut_where_r_0) /  #176 (line in Coconut source)
                    _coconut_where_delta_0 + 2 if _coconut_where_g_0 == _coconut_where_high_0 else (_coconut_where_r_0 - _coconut_where_g_0) /  #177 (line in Coconut source)
                    _coconut_where_delta_0 + 4)  #178 (line in Coconut source)
                return Hsla(  #166 (line in Coconut source)
                    _math.trunc(60 * _coconut_where_sextant_1) % 360, round(100 * _coconut_where_s_0, 1), round(100 * _coconut_where_l_0, 1), a)  #167 (line in Coconut source)


        if not _coconut_match_check_7:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #180 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, Hsla):  #180 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_29  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_7 = True  #180 (line in Coconut source)
            if _coconut_match_check_7:  #180 (line in Coconut source)
                c = _coconut_match_set_name_c  #180 (line in Coconut source)

                return c  #180 (line in Coconut source)



        if _coconut_match_check_7 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toHsla', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




@_coconut_tco  #183 (line in Coconut source)
def lighten(factor: float, c: Color) -> Color:  #183 (line in Coconut source)
    """
    lighten :: Float -> Color -> Color
    -- closer to white: 0 is no change, and 1 is white
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(lerp)(factor, c, Rgba(255, 255, 255, c.alpha))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lighten)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def darken(factor: float, c: Color) -> Color:  #191 (line in Coconut source)
    """
    darken :: Float -> Color -> Color
    -- closer to black
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(lerp)(factor, c, Rgba(0, 0, 0, c.alpha))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(darken)  #191 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def lerp(factor: float, start: Color, end: Color) -> Color:  #199 (line in Coconut source)
        """
    lerp :: Float -> Color -> Color -> Color
    -- a color on the way from one to another
    """  #199 (line in Coconut source)

        if _coconut.isinstance(start, Hsla):  #205 (line in Coconut source)
            _coconut_case_start_0 = start  #205 (line in Coconut source)
            return toHsla(lerp(factor, toRgba(_coconut_case_start_0), end))  #205 (line in Coconut source)
        if _coconut.isinstance(end, Hsla):  #206 (line in Coconut source)
            _coconut_case_end_0 = end  #206 (line in Coconut source)
            return toHsla(lerp(factor, start, toRgba(_coconut_case_end_0)))  #206 (line in Coconut source)
        if _coconut.isinstance(start, Rgba) and _coconut.isinstance(end, Rgba):  #207 (line in Coconut source)
            r1 = start.red  #207 (line in Coconut source)
            g1 = start.green  #207 (line in Coconut source)
            b1 = start.blue  #207 (line in Coconut source)
            a1 = start.alpha  #207 (line in Coconut source)
            r2 = end.red  #207 (line in Coconut source)
            g2 = end.green  #207 (line in Coconut source)
            b2 = end.blue  #207 (line in Coconut source)
            a2 = end.alpha  #207 (line in Coconut source)
            @_coconut_tco  #210 (line in Coconut source)
            def _coconut_where_part_1(x: int, y: int) -> int:  #210 (line in Coconut source)
                return _coconut_tail_call_of(_clamp)(x + _math.trunc((y - x) * factor))  #210 (line in Coconut source)


            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_1, None, lambda: {"int": lambda: int})  #210 (line in Coconut source)


            return Rgba(  #207 (line in Coconut source)
                _coconut_where_part_1(r1, r2), _coconut_where_part_1(g1, g2), _coconut_where_part_1(b1, b2), a1 + (a2 - a1) * factor)  #208 (line in Coconut source)

        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('0 factor, start, end', {"factor": 'float', "start": 'Color', "end": 'Color', "return": 'Color'})  #199 (line in Coconut source)
    def lerp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
        """
    lerp :: Float -> Color -> Color -> Color
    -- a color on the way from one to another
    """  #199 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_8:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("factor" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("factor")  #205 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #205 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #205 (line in Coconut source)
                _coconut_match_set_name_factor = _coconut_match_temp_30  #205 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_32  #205 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, Hsla):  #205 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_31  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_8 = True  #205 (line in Coconut source)
            if _coconut_match_check_8:  #205 (line in Coconut source)
                factor = _coconut_match_set_name_factor  #205 (line in Coconut source)
                start = _coconut_match_set_name_start  #205 (line in Coconut source)
                end = _coconut_match_set_name_end  #205 (line in Coconut source)

                return _coconut_tail_call_of(toHsla)(lerp(factor, toRgba(start), end))  #205 (line in Coconut source)

        if not _coconut_match_check_8:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("factor" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("factor")  #206 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #206 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #206 (line in Coconut source)
                _coconut_match_set_name_factor = _coconut_match_temp_33  #206 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_34  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, Hsla):  #206 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_35  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_8 = True  #206 (line in Coconut source)
            if _coconut_match_check_8:  #206 (line in Coconut source)
                factor = _coconut_match_set_name_factor  #206 (line in Coconut source)
                start = _coconut_match_set_name_start  #206 (line in Coconut source)
                end = _coconut_match_set_name_end  #206 (line in Coconut source)

                return _coconut_tail_call_of(toHsla)(lerp(factor, start, toRgba(end)))  #206 (line in Coconut source)

        if not _coconut_match_check_8:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("factor" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                _coconut_match_set_name_factor = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #207 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #207 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_36, Rgba)) and (_coconut.isinstance(_coconut_match_temp_37, Rgba)):  #207 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Rgba and _coconut.len(_coconut_match_temp_36) == 4 else _coconut_match_data_fields(_coconut_match_temp_36, Rgba, 'Rgba', 4)  #207 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Rgba and _coconut.len(_coconut_match_temp_37) == 4 else _coconut_match_data_fields(_coconut_match_temp_37, Rgba, 'Rgba', 4)  #207 (line in Coconut source)
                    if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_39 is not None):  #207 (line in Coconut source)
                        _coconut_match_set_name_r1 = _coconut_match_temp_38[0]  #207 (line in Coconut source)
                        _coconut_match_set_name_g1 = _coconut_match_temp_38[1]  #207 (line in Coconut source)
                        _coconut_match_set_name_b1 = _coconut_match_temp_38[2]  #207 (line in Coconut source)
                        _coconut_match_set_name_a1 = _coconut_match_temp_38[3]  #207 (line in Coconut source)
                        _coconut_match_set_name_r2 = _coconut_match_temp_39[0]  #207 (line in Coconut source)
                        _coconut_match_set_name_g2 = _coconut_match_temp_39[1]  #207 (line in Coconut source)
                        _coconut_match_set_name_b2 = _coconut_match_temp_39[2]  #207 (line in Coconut source)
                        _coconut_match_set_name_a2 = _coconut_match_temp_39[3]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_8 = True  #207 (line in Coconut source)
            if _coconut_match_check_8:  #207 (line in Coconut source)
                factor = _coconut_match_set_name_factor  #207 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #207 (line in Coconut source)
                g1 = _coconut_match_set_name_g1  #207 (line in Coconut source)
                b1 = _coconut_match_set_name_b1  #207 (line in Coconut source)
                a1 = _coconut_match_set_name_a1  #207 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #207 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #207 (line in Coconut source)
                b2 = _coconut_match_set_name_b2  #207 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #207 (line in Coconut source)

                @_coconut_tco  #210 (line in Coconut source)
                def _coconut_where_part_1(x: int, y: int) -> int:  #210 (line in Coconut source)
                    return _coconut_tail_call_of(_clamp)(x + _math.trunc((y - x) * factor))  #210 (line in Coconut source)


                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_part_1, None, lambda: {"int": lambda: int})  #210 (line in Coconut source)


                return Rgba(  #207 (line in Coconut source)
                    _coconut_where_part_1(r1, r2), _coconut_where_part_1(g1, g2), _coconut_where_part_1(b1, b2), a1 + (a2 - a1) * factor)  #208 (line in Coconut source)


        if _coconut_match_check_8 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lerp', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




def parse(s: str) -> Color:  #213 (line in Coconut source)
    """
    parse :: Text -> Color
    -- from hexadecimal, with 1 or 2 digits for each of red, green, blue, and (optionally) alpha
    """  #217 (line in Coconut source)
    if _re.fullmatch("#([0-9a-fA-F]{3,4}|([0-9a-fA-F]{2}){3,4})", s) is None:  #218 (line in Coconut source)
        raise ValueError(f"Invalid color string {s!r}")  #219 (line in Coconut source)
    digits = s[1:] if len(s) > 5 else "".join((2 * d for d in s[1:]))  #220 (line in Coconut source)
    parts = [int("".join(pair), 16) for pair in zip(digits[::2], digits[1::2])]  #221 (line in Coconut source)
    return Rgba(parts[0], parts[1], parts[2], parts[3] / 255 if len(parts) == 4 else 1)  #222 (line in Coconut source)


#: aliceblue, antiquewhite, aqua, aquamarine, azure, beige, bisque, black,
#:     blanchedalmond, blue, blueviolet, brown, burlywood, cadetblue, chartreuse,
#:     chocolate, coral, cornflowerblue, cornsilk, crimson, cyan, darkblue, darkcyan,
#:     darkgoldenrod, darkgray, darkgreen, darkgrey, darkkhaki, darkmagenta,
#:     darkolivegreen, darkorange, darkorchid, darkred, darksalmon, darkseagreen,
#:     darkslateblue, darkslategray, darkslategrey, darkturquoise, darkviolet, deeppink,
#:     deepskyblue, dimgray, dimgrey, dodgerblue, firebrick, floralwhite, forestgreen,
#:     fuchsia, gainsboro, ghostwhite, gold, goldenrod, gray, green, greenyellow, grey,
#:     honeydew, hotpink, indianred, indigo, ivory, khaki, lavender, lavenderblush,
#:     lawngreen, lemonchiffon, lightblue, lightcoral, lightcyan, lightgoldenrodyellow,
#:     lightgray, lightgreen, lightgrey, lightpink, lightsalmon, lightseagreen,
#:     lightskyblue, lightslategray, lightslategrey, lightsteelblue, lightyellow, lime,
#:     limegreen, linen, magenta, maroon, mediumaquamarine, mediumblue, mediumorchid,
#:     mediumpurple, mediumseagreen, mediumslateblue, mediumspringgreen,
#:     mediumturquoise, mediumvioletred, midnightblue, mintcream, mistyrose, moccasin,
#:     navajowhite, navy, oldlace, olive, olivedrab, orange, orangered, orchid,
#:     palegoldenrod, palegreen, paleturquoise, palevioletred, papayawhip, peachpuff,
#:     peru, pink, plum, powderblue, purple, red, rosybrown, royalblue, saddlebrown,
#:     salmon, sandybrown, seagreen, seashell, sienna, silver, skyblue, slateblue,
#:     slategray, slategrey, snow, springgreen, steelblue, tan, teal, thistle, tomato,
#:     turquoise, violet, wheat, white, whitesmoke, yellow, yellowgreen :: Color
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #213 (line in Coconut source)


aliceblue: Color = Rgba(240, 248, 255, 1)  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)
antiquewhite: Color = Rgba(250, 235, 215, 1)  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)
aqua: Color = Rgba(0, 255, 255, 1)  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #248 (line in Coconut source)
aquamarine: Color = Rgba(127, 255, 212, 1)  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)
azure: Color = Rgba(240, 255, 255, 1)  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)
beige: Color = Rgba(245, 245, 220, 1)  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)
bisque: Color = Rgba(255, 228, 196, 1)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)
black: Color = Rgba(0, 0, 0, 1)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)
blanchedalmond: Color = Rgba(255, 235, 205, 1)  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
blue: Color = Rgba(0, 0, 255, 1)  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
blueviolet: Color = Rgba(138, 43, 226, 1)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
brown: Color = Rgba(165, 42, 42, 1)  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)
burlywood: Color = Rgba(222, 184, 135, 1)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)
cadetblue: Color = Rgba(95, 158, 160, 1)  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)
chartreuse: Color = Rgba(127, 255, 0, 1)  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
chocolate: Color = Rgba(210, 105, 30, 1)  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
coral: Color = Rgba(255, 127, 80, 1)  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)
cornflowerblue: Color = Rgba(100, 149, 237, 1)  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)
cornsilk: Color = Rgba(255, 248, 220, 1)  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)
crimson: Color = Rgba(220, 20, 60, 1)  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
cyan: Color = Rgba(0, 255, 255, 1)  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)
darkblue: Color = Rgba(0, 0, 139, 1)  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)
darkcyan: Color = Rgba(0, 139, 139, 1)  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)
darkgoldenrod: Color = Rgba(184, 134, 11, 1)  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)
darkgray: Color = Rgba(169, 169, 169, 1)  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #270 (line in Coconut source)
darkgreen: Color = Rgba(0, 100, 0, 1)  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)
darkgrey: Color = Rgba(169, 169, 169, 1)  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)
darkkhaki: Color = Rgba(189, 183, 107, 1)  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)
darkmagenta: Color = Rgba(139, 0, 139, 1)  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)
darkolivegreen: Color = Rgba(85, 107, 47, 1)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
darkorange: Color = Rgba(255, 140, 0, 1)  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)
darkorchid: Color = Rgba(153, 50, 204, 1)  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)
darkred: Color = Rgba(139, 0, 0, 1)  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)
darksalmon: Color = Rgba(233, 150, 122, 1)  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)
darkseagreen: Color = Rgba(143, 188, 143, 1)  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)
darkslateblue: Color = Rgba(72, 61, 139, 1)  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)
darkslategray: Color = Rgba(47, 79, 79, 1)  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)
darkslategrey: Color = Rgba(47, 79, 79, 1)  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)
darkturquoise: Color = Rgba(0, 206, 209, 1)  #284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)
darkviolet: Color = Rgba(148, 0, 211, 1)  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)
deeppink: Color = Rgba(255, 20, 147, 1)  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)
deepskyblue: Color = Rgba(0, 191, 255, 1)  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #287 (line in Coconut source)
dimgray: Color = Rgba(105, 105, 105, 1)  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)
dimgrey: Color = Rgba(105, 105, 105, 1)  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #289 (line in Coconut source)
dodgerblue: Color = Rgba(30, 144, 255, 1)  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)
firebrick: Color = Rgba(178, 34, 34, 1)  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)
floralwhite: Color = Rgba(255, 250, 240, 1)  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)
forestgreen: Color = Rgba(34, 139, 34, 1)  #293 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #293 (line in Coconut source)
fuchsia: Color = Rgba(255, 0, 255, 1)  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)
gainsboro: Color = Rgba(220, 220, 220, 1)  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)
ghostwhite: Color = Rgba(248, 248, 255, 1)  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)
gold: Color = Rgba(255, 215, 0, 1)  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)
goldenrod: Color = Rgba(218, 165, 32, 1)  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)
gray: Color = Rgba(128, 128, 128, 1)  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)
green: Color = Rgba(0, 128, 0, 1)  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)
greenyellow: Color = Rgba(173, 255, 47, 1)  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)
grey: Color = Rgba(128, 128, 128, 1)  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)
honeydew: Color = Rgba(240, 255, 240, 1)  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)
hotpink: Color = Rgba(255, 105, 180, 1)  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)
indianred: Color = Rgba(205, 92, 92, 1)  #305 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)
indigo: Color = Rgba(75, 0, 130, 1)  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)
ivory: Color = Rgba(255, 255, 240, 1)  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #307 (line in Coconut source)
khaki: Color = Rgba(240, 230, 140, 1)  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)
lavender: Color = Rgba(230, 230, 250, 1)  #309 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #309 (line in Coconut source)
lavenderblush: Color = Rgba(255, 240, 245, 1)  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #310 (line in Coconut source)
lawngreen: Color = Rgba(124, 252, 0, 1)  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)
lemonchiffon: Color = Rgba(255, 250, 205, 1)  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)
lightblue: Color = Rgba(173, 216, 230, 1)  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)
lightcoral: Color = Rgba(240, 128, 128, 1)  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)
lightcyan: Color = Rgba(224, 255, 255, 1)  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)
lightgoldenrodyellow: Color = Rgba(250, 250, 210, 1)  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)
lightgray: Color = Rgba(211, 211, 211, 1)  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)
lightgreen: Color = Rgba(144, 238, 144, 1)  #318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)
lightgrey: Color = Rgba(211, 211, 211, 1)  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)
lightpink: Color = Rgba(255, 182, 193, 1)  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)
lightsalmon: Color = Rgba(255, 160, 122, 1)  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)
lightseagreen: Color = Rgba(32, 178, 170, 1)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)
lightskyblue: Color = Rgba(135, 206, 250, 1)  #323 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #323 (line in Coconut source)
lightslategray: Color = Rgba(119, 136, 153, 1)  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)
lightslategrey: Color = Rgba(119, 136, 153, 1)  #325 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #325 (line in Coconut source)
lightsteelblue: Color = Rgba(176, 196, 222, 1)  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)
lightyellow: Color = Rgba(255, 255, 224, 1)  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)
lime: Color = Rgba(0, 255, 0, 1)  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)
limegreen: Color = Rgba(50, 205, 50, 1)  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)
linen: Color = Rgba(250, 240, 230, 1)  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)
magenta: Color = Rgba(255, 0, 255, 1)  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)
maroon: Color = Rgba(128, 0, 0, 1)  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)
mediumaquamarine: Color = Rgba(102, 205, 170, 1)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)
mediumblue: Color = Rgba(0, 0, 205, 1)  #334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)
mediumorchid: Color = Rgba(186, 85, 211, 1)  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)
mediumpurple: Color = Rgba(147, 112, 219, 1)  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)
mediumseagreen: Color = Rgba(60, 179, 113, 1)  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)
mediumslateblue: Color = Rgba(123, 104, 238, 1)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)
mediumspringgreen: Color = Rgba(0, 250, 154, 1)  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)
mediumturquoise: Color = Rgba(72, 209, 204, 1)  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)
mediumvioletred: Color = Rgba(199, 21, 133, 1)  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)
midnightblue: Color = Rgba(25, 25, 112, 1)  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)
mintcream: Color = Rgba(245, 255, 250, 1)  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)
mistyrose: Color = Rgba(255, 228, 225, 1)  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)
moccasin: Color = Rgba(255, 228, 181, 1)  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)
navajowhite: Color = Rgba(255, 222, 173, 1)  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #346 (line in Coconut source)
navy: Color = Rgba(0, 0, 128, 1)  #347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #347 (line in Coconut source)
oldlace: Color = Rgba(253, 245, 230, 1)  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)
olive: Color = Rgba(128, 128, 0, 1)  #349 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)
olivedrab: Color = Rgba(107, 142, 35, 1)  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)
orange: Color = Rgba(255, 165, 0, 1)  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)
orangered: Color = Rgba(255, 69, 0, 1)  #352 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #352 (line in Coconut source)
orchid: Color = Rgba(218, 112, 214, 1)  #353 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #353 (line in Coconut source)
palegoldenrod: Color = Rgba(238, 232, 170, 1)  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)
palegreen: Color = Rgba(152, 251, 152, 1)  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)
paleturquoise: Color = Rgba(175, 238, 238, 1)  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)
palevioletred: Color = Rgba(219, 112, 147, 1)  #357 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #357 (line in Coconut source)
papayawhip: Color = Rgba(255, 239, 213, 1)  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)
peachpuff: Color = Rgba(255, 218, 185, 1)  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)
peru: Color = Rgba(205, 133, 63, 1)  #360 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #360 (line in Coconut source)
pink: Color = Rgba(255, 192, 203, 1)  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)
plum: Color = Rgba(221, 160, 221, 1)  #362 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)
powderblue: Color = Rgba(176, 224, 230, 1)  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)
purple: Color = Rgba(128, 0, 128, 1)  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #364 (line in Coconut source)
red: Color = Rgba(255, 0, 0, 1)  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)
rosybrown: Color = Rgba(188, 143, 143, 1)  #366 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #366 (line in Coconut source)
royalblue: Color = Rgba(65, 105, 225, 1)  #367 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #367 (line in Coconut source)
saddlebrown: Color = Rgba(139, 69, 19, 1)  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)
salmon: Color = Rgba(250, 128, 114, 1)  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)
sandybrown: Color = Rgba(244, 164, 96, 1)  #370 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #370 (line in Coconut source)
seagreen: Color = Rgba(46, 139, 87, 1)  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #371 (line in Coconut source)
seashell: Color = Rgba(255, 245, 238, 1)  #372 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #372 (line in Coconut source)
sienna: Color = Rgba(160, 82, 45, 1)  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)
silver: Color = Rgba(192, 192, 192, 1)  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #374 (line in Coconut source)
skyblue: Color = Rgba(135, 206, 235, 1)  #375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #375 (line in Coconut source)
slateblue: Color = Rgba(106, 90, 205, 1)  #376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #376 (line in Coconut source)
slategray: Color = Rgba(112, 128, 144, 1)  #377 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #377 (line in Coconut source)
slategrey: Color = Rgba(112, 128, 144, 1)  #378 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #378 (line in Coconut source)
snow: Color = Rgba(255, 250, 250, 1)  #379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)
springgreen: Color = Rgba(0, 255, 127, 1)  #380 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #380 (line in Coconut source)
steelblue: Color = Rgba(70, 130, 180, 1)  #381 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #381 (line in Coconut source)
tan: Color = Rgba(210, 180, 140, 1)  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)
teal: Color = Rgba(0, 128, 128, 1)  #383 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #383 (line in Coconut source)
thistle: Color = Rgba(216, 191, 216, 1)  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)
tomato: Color = Rgba(255, 99, 71, 1)  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #385 (line in Coconut source)
turquoise: Color = Rgba(64, 224, 208, 1)  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)
violet: Color = Rgba(238, 130, 238, 1)  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)
wheat: Color = Rgba(245, 222, 179, 1)  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)
white: Color = Rgba(255, 255, 255, 1)  #389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)
whitesmoke: Color = Rgba(245, 245, 245, 1)  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)
yellow: Color = Rgba(255, 255, 0, 1)  #391 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #391 (line in Coconut source)
yellowgreen: Color = Rgba(154, 205, 50, 1)  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)

__all__ = [  #394 (line in Coconut source)
    "Colored",  #395 (line in Coconut source)
    "aliceblue",  #396 (line in Coconut source)
    "antiquewhite",  #397 (line in Coconut source)
    "aqua",  #398 (line in Coconut source)
    "aquamarine",  #399 (line in Coconut source)
    "azure",  #400 (line in Coconut source)
    "beige",  #401 (line in Coconut source)
    "bisque",  #402 (line in Coconut source)
    "black",  #403 (line in Coconut source)
    "blanchedalmond",  #404 (line in Coconut source)
    "blue",  #405 (line in Coconut source)
    "blueviolet",  #406 (line in Coconut source)
    "brown",  #407 (line in Coconut source)
    "burlywood",  #408 (line in Coconut source)
    "cadetblue",  #409 (line in Coconut source)
    "chartreuse",  #410 (line in Coconut source)
    "chocolate",  #411 (line in Coconut source)
    "coral",  #412 (line in Coconut source)
    "cornflowerblue",  #413 (line in Coconut source)
    "cornsilk",  #414 (line in Coconut source)
    "crimson",  #415 (line in Coconut source)
    "cyan",  #416 (line in Coconut source)
    "darkblue",  #417 (line in Coconut source)
    "darkcyan",  #418 (line in Coconut source)
    "darkgoldenrod",  #419 (line in Coconut source)
    "darkgray",  #420 (line in Coconut source)
    "darkgreen",  #421 (line in Coconut source)
    "darkgrey",  #422 (line in Coconut source)
    "darkkhaki",  #423 (line in Coconut source)
    "darkmagenta",  #424 (line in Coconut source)
    "darkolivegreen",  #425 (line in Coconut source)
    "darkorange",  #426 (line in Coconut source)
    "darkorchid",  #427 (line in Coconut source)
    "darkred",  #428 (line in Coconut source)
    "darksalmon",  #429 (line in Coconut source)
    "darkseagreen",  #430 (line in Coconut source)
    "darkslateblue",  #431 (line in Coconut source)
    "darkslategray",  #432 (line in Coconut source)
    "darkslategrey",  #433 (line in Coconut source)
    "darkturquoise",  #434 (line in Coconut source)
    "darkviolet",  #435 (line in Coconut source)
    "deeppink",  #436 (line in Coconut source)
    "deepskyblue",  #437 (line in Coconut source)
    "dimgray",  #438 (line in Coconut source)
    "dimgrey",  #439 (line in Coconut source)
    "dodgerblue",  #440 (line in Coconut source)
    "firebrick",  #441 (line in Coconut source)
    "floralwhite",  #442 (line in Coconut source)
    "forestgreen",  #443 (line in Coconut source)
    "fuchsia",  #444 (line in Coconut source)
    "gainsboro",  #445 (line in Coconut source)
    "ghostwhite",  #446 (line in Coconut source)
    "gold",  #447 (line in Coconut source)
    "goldenrod",  #448 (line in Coconut source)
    "gray",  #449 (line in Coconut source)
    "green",  #450 (line in Coconut source)
    "greenyellow",  #451 (line in Coconut source)
    "grey",  #452 (line in Coconut source)
    "honeydew",  #453 (line in Coconut source)
    "hotpink",  #454 (line in Coconut source)
    "indianred",  #455 (line in Coconut source)
    "indigo",  #456 (line in Coconut source)
    "ivory",  #457 (line in Coconut source)
    "khaki",  #458 (line in Coconut source)
    "lavender",  #459 (line in Coconut source)
    "lavenderblush",  #460 (line in Coconut source)
    "lawngreen",  #461 (line in Coconut source)
    "lemonchiffon",  #462 (line in Coconut source)
    "lightblue",  #463 (line in Coconut source)
    "lightcoral",  #464 (line in Coconut source)
    "lightcyan",  #465 (line in Coconut source)
    "lightgoldenrodyellow",  #466 (line in Coconut source)
    "lightgray",  #467 (line in Coconut source)
    "lightgreen",  #468 (line in Coconut source)
    "lightgrey",  #469 (line in Coconut source)
    "lightpink",  #470 (line in Coconut source)
    "lightsalmon",  #471 (line in Coconut source)
    "lightseagreen",  #472 (line in Coconut source)
    "lightskyblue",  #473 (line in Coconut source)
    "lightslategray",  #474 (line in Coconut source)
    "lightslategrey",  #475 (line in Coconut source)
    "lightsteelblue",  #476 (line in Coconut source)
    "lightyellow",  #477 (line in Coconut source)
    "lime",  #478 (line in Coconut source)
    "limegreen",  #479 (line in Coconut source)
    "linen",  #480 (line in Coconut source)
    "magenta",  #481 (line in Coconut source)
    "maroon",  #482 (line in Coconut source)
    "mediumaquamarine",  #483 (line in Coconut source)
    "mediumblue",  #484 (line in Coconut source)
    "mediumorchid",  #485 (line in Coconut source)
    "mediumpurple",  #486 (line in Coconut source)
    "mediumseagreen",  #487 (line in Coconut source)
    "mediumslateblue",  #488 (line in Coconut source)
    "mediumspringgreen",  #489 (line in Coconut source)
    "mediumturquoise",  #490 (line in Coconut source)
    "mediumvioletred",  #491 (line in Coconut source)
    "midnightblue",  #492 (line in Coconut source)
    "mintcream",  #493 (line in Coconut source)
    "mistyrose",  #494 (line in Coconut source)
    "moccasin",  #495 (line in Coconut source)
    "navajowhite",  #496 (line in Coconut source)
    "navy",  #497 (line in Coconut source)
    "oldlace",  #498 (line in Coconut source)
    "olive",  #499 (line in Coconut source)
    "olivedrab",  #500 (line in Coconut source)
    "orange",  #501 (line in Coconut source)
    "orangered",  #502 (line in Coconut source)
    "orchid",  #503 (line in Coconut source)
    "palegoldenrod",  #504 (line in Coconut source)
    "palegreen",  #505 (line in Coconut source)
    "paleturquoise",  #506 (line in Coconut source)
    "palevioletred",  #507 (line in Coconut source)
    "papayawhip",  #508 (line in Coconut source)
    "peachpuff",  #509 (line in Coconut source)
    "peru",  #510 (line in Coconut source)
    "pink",  #511 (line in Coconut source)
    "plum",  #512 (line in Coconut source)
    "powderblue",  #513 (line in Coconut source)
    "purple",  #514 (line in Coconut source)
    "red",  #515 (line in Coconut source)
    "rosybrown",  #516 (line in Coconut source)
    "royalblue",  #517 (line in Coconut source)
    "saddlebrown",  #518 (line in Coconut source)
    "salmon",  #519 (line in Coconut source)
    "sandybrown",  #520 (line in Coconut source)
    "seagreen",  #521 (line in Coconut source)
    "seashell",  #522 (line in Coconut source)
    "sienna",  #523 (line in Coconut source)
    "silver",  #524 (line in Coconut source)
    "skyblue",  #525 (line in Coconut source)
    "slateblue",  #526 (line in Coconut source)
    "slategray",  #527 (line in Coconut source)
    "slategrey",  #528 (line in Coconut source)
    "snow",  #529 (line in Coconut source)
    "springgreen",  #530 (line in Coconut source)
    "steelblue",  #531 (line in Coconut source)
    "tan",  #532 (line in Coconut source)
    "teal",  #533 (line in Coconut source)
    "thistle",  #534 (line in Coconut source)
    "tomato",  #535 (line in Coconut source)
    "turquoise",  #536 (line in Coconut source)
    "violet",  #537 (line in Coconut source)
    "wheat",  #538 (line in Coconut source)
    "white",  #539 (line in Coconut source)
    "whitesmoke",  #540 (line in Coconut source)
    "yellow",  #541 (line in Coconut source)
    "yellowgreen",  #542 (line in Coconut source)
    "Color",  #543 (line in Coconut source)
    "Rgba",  #544 (line in Coconut source)
    "Hsla",  #545 (line in Coconut source)
    "rgba",  #546 (line in Coconut source)
    "rgb",  #547 (line in Coconut source)
    "hsla",  #548 (line in Coconut source)
    "hsl",  #549 (line in Coconut source)
    "grayish",  #550 (line in Coconut source)
    "transparent",  #551 (line in Coconut source)
    "setR",  #552 (line in Coconut source)
    "setG",  #553 (line in Coconut source)
    "setB",  #554 (line in Coconut source)
    "setA",  #555 (line in Coconut source)
    "toRgba",  #556 (line in Coconut source)
    "toHsla",  #557 (line in Coconut source)
    "lighten",  #558 (line in Coconut source)
    "darken",  #559 (line in Coconut source)
    "lerp",  #560 (line in Coconut source)
    "parse"]  #561 (line in Coconut source)
