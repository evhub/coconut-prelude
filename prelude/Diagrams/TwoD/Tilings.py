#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdcb72da0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Tilings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Tilings (the diagrams-contrib package): the plane covered with
regular polygons, in each of the ways where all of its corners are alike.

    drawTiling(t3464, 10, 10)

Their names are the numbers of sides around each corner. Where points are is
calculated exactly, with numbers that have square roots of 2, 3, and 6.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction  #12 (line in Coconut source)

from prelude.base.classes import mconcat  #14 (line in Coconut source)
from prelude.base.deriving import Bounded  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Enum  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.deriving import Read  #15 (line in Coconut source)
from prelude.base.types import error  #16 (line in Coconut source)
from prelude.Data.Colour import Colour  #17 (line in Coconut source)
from prelude.Data.Colour.Names import blueviolet  #18 (line in Coconut source)
from prelude.Data.Colour.Names import cornflowerblue  #18 (line in Coconut source)
from prelude.Data.Colour.Names import lightsteelblue  #18 (line in Coconut source)
from prelude.Data.Colour.Names import mediumseagreen  #18 (line in Coconut source)
from prelude.Data.Colour.Names import yellow  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import lineWidth  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import none  #25 (line in Coconut source)
from prelude.Diagrams.Combinators import withEnvelope  #26 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyStyle  #27 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #27 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #28 (line in Coconut source)
from prelude.Diagrams.Located import at  #29 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #30 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromVertices  #30 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #31 (line in Coconut source)
from prelude.Diagrams.TrailLike import _coconut_op_U7e_U7e  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fillColor  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #33 (line in Coconut source)
from prelude.Linear.Affine import P  #34 (line in Coconut source)
from prelude.Linear.Affine import Point  #34 (line in Coconut source)
from prelude.Linear.V2 import V2  #35 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    def _q236(x: T.Any) -> Q236:  #38 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Q236, _coconut.typing.cast(Q236, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #40 (line in Coconut source)
            _coconut_case_x_0 = x  #40 (line in Coconut source)
            return _coconut_case_x_0  #40 (line in Coconut source)
        return Q236(x, 0, 0, 0)  #41 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Q236'})  #38 (line in Coconut source)
    def _q236(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Q236):  #40 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)

                return x  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return Q236(x, 0, 0, 0)  #41 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _q236', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Q236(_coconut.data_ops, _coconut.NamedTuple("Q236", [("ones", '_coconut.typing.Union[int, Fraction]'), ("roots2", '_coconut.typing.Union[int, Fraction]'), ("roots3", '_coconut.typing.Union[int, Fraction]'), ("roots6", '_coconut.typing.Union[int, Fraction]')])):  #44 (line in Coconut source)
        pass  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_data_fields_Q236 = _coconut.NamedTuple("Q236", [("ones", '_coconut.typing.Union[int, Fraction]'), ("roots2", '_coconut.typing.Union[int, Fraction]'), ("roots3", '_coconut.typing.Union[int, Fraction]'), ("roots6", '_coconut.typing.Union[int, Fraction]')])  #44 (line in Coconut source)
class Q236(_coconut_data_fields_Q236):  #44 (line in Coconut source)
    """
    data Q236 = Q236 Rational Rational Rational Rational
    -- a + b*sqrt(2) + c*sqrt(3) + d*sqrt(6), which is ordered by the parts
    """  #53 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('ones', 'roots2', 'roots3', 'roots6')  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        ones: _coconut.typing.Union[int, Fraction]  #44 (line in Coconut source)
        roots2: _coconut.typing.Union[int, Fraction]  #44 (line in Coconut source)
        roots3: _coconut.typing.Union[int, Fraction]  #44 (line in Coconut source)
        roots6: _coconut.typing.Union[int, Fraction]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ones, roots2, roots3, roots6,) = _coconut.data_field_getters(4)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __add__(self, other: T.Any) -> Q236:  #55 (line in Coconut source)
        (a, b, c, d), (e, f, g, h) = self, _q236(other)  #56 (line in Coconut source)
        return Q236(a + e, b + f, c + g, d + h)  #57 (line in Coconut source)


    def __radd__(self, other: T.Any) -> Q236:  #59 (line in Coconut source)
        return self + other  #59 (line in Coconut source)


    def __neg__(self) -> Q236:  #61 (line in Coconut source)
        return Q236(*(-x for x in self))  #61 (line in Coconut source)


    def __sub__(self, other: T.Any) -> Q236:  #63 (line in Coconut source)
        return self + (-_q236(other))  #63 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> Q236:  #65 (line in Coconut source)
        return -self + other  #65 (line in Coconut source)


    def __mul__(self, other: T.Any) -> Q236:  #67 (line in Coconut source)
        (a, b, c, d), (e, f, g, h) = self, _q236(other)  #68 (line in Coconut source)
        return Q236(  #69 (line in Coconut source)
            a * e + 2 * b * f + 3 * c * g + 6 * d * h,  #70 (line in Coconut source)
            a * f + b * e + 3 * c * h + 3 * d * g,  #71 (line in Coconut source)
            a * g + 2 * b * h + c * e + 2 * d * f,  #72 (line in Coconut source)
            a * h + b * g + c * f + d * e)  #73 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> Q236:  #76 (line in Coconut source)
        return self * other  #76 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> Q236:  #78 (line in Coconut source)
        return self * _reciprocal(_q236(other))  #78 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> Q236:  #80 (line in Coconut source)
        return _q236(other) * _reciprocal(self)  #80 (line in Coconut source)


    def __abs__(self) -> Q236:  #82 (line in Coconut source)
        return Q236(*(abs(x) for x in self))  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __float__(self) -> float:  #84 (line in Coconut source)
        return _coconut_tail_call_of(toFloating)(self)  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ones', 'roots2', 'roots3', 'roots6'))  #84 (line in Coconut source)

def _reciprocal(x: Q236) -> Q236:  #87 (line in Coconut source)
    a, b, c, d = x  #88 (line in Coconut source)
    conjugate = Q236(a, -b, -c, d)  #89 (line in Coconut source)
    r, _, _, s = x * conjugate  #90 (line in Coconut source)
    other = Q236(r, 0, 0, -s)  #91 (line in Coconut source)
    whole = Fraction(r * r - 6 * s * s)  #92 (line in Coconut source)
    return Q236(*(_simplest(y / whole) for y in conjugate * other))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reciprocal)  #87 (line in Coconut source)


def _simplest(x: Fraction) -> _coconut.typing.Union[int, Fraction]:  #96 (line in Coconut source)
    return x.numerator if x.denominator == 1 else x  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplest)  #96 (line in Coconut source)


def toFloating(x: Q236) -> float:  #99 (line in Coconut source)
    """
    toFloating :: Floating n => Q236 -> n
    """  #102 (line in Coconut source)
    return float(x.ones) + x.roots2 * 2**0.5 + x.roots3 * 3**0.5 + x.roots6 * 6**0.5  #103 (line in Coconut source)


#: rt2, rt3, rt6 :: Q236
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFloating)  #99 (line in Coconut source)


rt2 = Q236(0, 1, 0, 0)  #107 (line in Coconut source)
rt3 = Q236(0, 0, 1, 0)  #108 (line in Coconut source)
rt6 = Q236(0, 0, 0, 1)  #109 (line in Coconut source)

#: type Q2 = V2 Q236
if TYPE_CHECKING:  #112 (line in Coconut source)
    Q2 = _coconut.TypeAliasType("Q2", 'V2[Q236]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    Q2 = _coconut_type_alias('Q2', 'V2[Q236]', _coconut.globals())  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def toV2(v: Q2) -> V2[float]:  #115 (line in Coconut source)
    """
    toV2 :: Q2 -> V2 n
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(V2)(toFloating(v.x), toFloating(v.y))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toV2)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def toP2(v: Q2) -> Point:  #122 (line in Coconut source)
    """
    toP2 :: Q2 -> P2 n
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(P)(toV2(v))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toP2)  #122 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #129 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TilingPoly'))  #130 (line in Coconut source)
class _coconut_union_TilingPoly(_coconut.union_base):  #130 (line in Coconut source)
    """
    data TilingPoly = Triangle | Square | Hexagon | Octagon | Dodecagon
    """  #133 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Triangle], _coconut.typing.Type[Square], _coconut.typing.Type[Hexagon], _coconut.typing.Type[Octagon], _coconut.typing.Type[Dodecagon]], ...]]'  #130 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TilingPoly]]'  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        _coconut_union_variants = ('Triangle', 'Square', 'Hexagon', 'Octagon', 'Dodecagon')  #130 (line in Coconut source)
class Triangle(_coconut_union_TilingPoly, _coconut.collections.namedtuple("Triangle", ()), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ()  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

class Square(_coconut_union_TilingPoly, _coconut.collections.namedtuple("Square", ()), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ()  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)

class Hexagon(_coconut_union_TilingPoly, _coconut.collections.namedtuple("Hexagon", ()), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ()  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)

class Octagon(_coconut_union_TilingPoly, _coconut.collections.namedtuple("Octagon", ()), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ()  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

class Dodecagon(_coconut_union_TilingPoly, _coconut.collections.namedtuple("Dodecagon", ()), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ()  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)



if TYPE_CHECKING:  #130 (line in Coconut source)
    TilingPoly: _coconut.typing.TypeAlias = Triangle | Square | Hexagon | Octagon | Dodecagon  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    _coconut_union_TilingPoly.__union_variants__ = (Triangle, Square, Hexagon, Octagon, Dodecagon)  #130 (line in Coconut source)
    _coconut_union_TilingPoly.__union__ = _coconut_union_TilingPoly  #130 (line in Coconut source)
    TilingPoly = _coconut_union_TilingPoly  #130 (line in Coconut source)

if TYPE_CHECKING:  #141 (line in Coconut source)
    def polySides(p: TilingPoly) -> int:  #141 (line in Coconut source)
        """
    polySides :: Num a => TilingPoly -> a
    """  #141 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #141 (line in Coconut source)
            if _coconut.isinstance(p, Triangle) or _coconut.isinstance(p, Square) or _coconut.isinstance(p, Hexagon) or _coconut.isinstance(p, Octagon) or _coconut.isinstance(p, Dodecagon):  #141 (line in Coconut source)
                pass  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                _coconut.match_must_be_total(p)  #141 (line in Coconut source)
        if _coconut.isinstance(p, Triangle):  #146 (line in Coconut source)
            return 3  #146 (line in Coconut source)
        if _coconut.isinstance(p, Square):  #147 (line in Coconut source)
            return 4  #147 (line in Coconut source)
        if _coconut.isinstance(p, Hexagon):  #148 (line in Coconut source)
            return 6  #148 (line in Coconut source)
        if _coconut.isinstance(p, Octagon):  #149 (line in Coconut source)
            return 8  #149 (line in Coconut source)
        if _coconut.isinstance(p, Dodecagon):  #150 (line in Coconut source)
            return 12  #150 (line in Coconut source)


        raise _coconut.NotImplementedError  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'TilingPoly', "return": 'int'})  #141 (line in Coconut source)
    def polySides(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    polySides :: Num a => TilingPoly -> a
    """  #141 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Triangle):  #146 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Triangle, 'Triangle', 0)  #146 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)

                return 3  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Square):  #147 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Square, 'Square', 0)  #147 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)

                return 4  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Hexagon):  #148 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Hexagon, 'Hexagon', 0)  #148 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)

                return 6  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Octagon):  #149 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Octagon, 'Octagon', 0)  #149 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)

                return 8  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Dodecagon):  #150 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Dodecagon, 'Dodecagon', 0)  #150 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)

                return 12  #150 (line in Coconut source)



        if _coconut_match_check_1 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polySides', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def polyFromSides(n: int) -> TilingPoly:  #153 (line in Coconut source)
        """
    polyFromSides :: (Num a, Eq a, Show a) => a -> TilingPoly
    """  #153 (line in Coconut source)

        if n == 3:  #158 (line in Coconut source)
            return Triangle()  #158 (line in Coconut source)
        if n == 4:  #159 (line in Coconut source)
            return Square()  #159 (line in Coconut source)
        if n == 6:  #160 (line in Coconut source)
            return Hexagon()  #160 (line in Coconut source)
        if n == 8:  #161 (line in Coconut source)
            return Octagon()  #161 (line in Coconut source)
        if n == 12:  #162 (line in Coconut source)
            return Dodecagon()  #162 (line in Coconut source)
        return error(f"Bad polygon number: {n}")  #163 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'TilingPoly'})  #153 (line in Coconut source)
    def polyFromSides(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """
    polyFromSides :: (Num a, Eq a, Show a) => a -> TilingPoly
    """  #153 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)

                return Triangle()  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                return Square()  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                if _coconut_match_args[0] == 6:  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)

                return Hexagon()  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)

                return Octagon()  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                if _coconut_match_args[0] == 12:  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)

                return Dodecagon()  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #163 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_12  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                n = _coconut_match_set_name_n  #163 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Bad polygon number: {n}")  #163 (line in Coconut source)



        if _coconut_match_check_2 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polyFromSides', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




_half = Q236(Fraction(1, 2), 0, 0, 0)  #166 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def polyCos(p: TilingPoly) -> Q236:  #169 (line in Coconut source)
        """
    polyCos :: TilingPoly -> Q236
    -- of the angle inside of a polygon's corners (Haskell's is wrong for
    --  octagons, so that its t488 doesn't fit together)
    """  #169 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #169 (line in Coconut source)
            if _coconut.isinstance(p, Triangle) or _coconut.isinstance(p, Square) or _coconut.isinstance(p, Hexagon) or _coconut.isinstance(p, Octagon) or _coconut.isinstance(p, Dodecagon):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(p)  #169 (line in Coconut source)
        if _coconut.isinstance(p, Triangle):  #176 (line in Coconut source)
            return _half  #176 (line in Coconut source)
        if _coconut.isinstance(p, Square):  #177 (line in Coconut source)
            return _q236(0)  #177 (line in Coconut source)
        if _coconut.isinstance(p, Hexagon):  #178 (line in Coconut source)
            return -_half  #178 (line in Coconut source)
        if _coconut.isinstance(p, Octagon):  #179 (line in Coconut source)
            return -_half * rt2  #179 (line in Coconut source)
        if _coconut.isinstance(p, Dodecagon):  #180 (line in Coconut source)
            return -_half * rt3  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'TilingPoly', "return": 'Q236'})  #169 (line in Coconut source)
    def polyCos(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """
    polyCos :: TilingPoly -> Q236
    -- of the angle inside of a polygon's corners (Haskell's is wrong for
    --  octagons, so that its t488 doesn't fit together)
    """  #169 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        if not _coconut_match_check_3:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Triangle):  #176 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, Triangle, 'Triangle', 0)  #176 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_3 = True  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)

                return _half  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Square):  #177 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, Square, 'Square', 0)  #177 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)

                return _coconut_tail_call_of(_q236)(0)  #177 (line in Coconut source)

        if not _coconut_match_check_3:  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Hexagon):  #178 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, Hexagon, 'Hexagon', 0)  #178 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)

                return -_half  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Octagon):  #179 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Octagon, 'Octagon', 0)  #179 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_3 = True  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)

                return -_half * rt2  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Dodecagon):  #180 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Dodecagon, 'Dodecagon', 0)  #180 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)

                return -_half * rt3  #180 (line in Coconut source)



        if _coconut_match_check_3 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polyCos', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def polySin(p: TilingPoly) -> Q236:  #183 (line in Coconut source)
        """
    polySin :: TilingPoly -> Q236
    """  #183 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #183 (line in Coconut source)
            if _coconut.isinstance(p, Triangle) or _coconut.isinstance(p, Square) or _coconut.isinstance(p, Hexagon) or _coconut.isinstance(p, Octagon) or _coconut.isinstance(p, Dodecagon):  #183 (line in Coconut source)
                pass  #183 (line in Coconut source)
            else:  #183 (line in Coconut source)
                _coconut.match_must_be_total(p)  #183 (line in Coconut source)
        if _coconut.isinstance(p, Triangle):  #188 (line in Coconut source)
            return _half * rt3  #188 (line in Coconut source)
        if _coconut.isinstance(p, Square):  #189 (line in Coconut source)
            return _q236(1)  #189 (line in Coconut source)
        if _coconut.isinstance(p, Hexagon):  #190 (line in Coconut source)
            return _half * rt3  #190 (line in Coconut source)
        if _coconut.isinstance(p, Octagon):  #191 (line in Coconut source)
            return _half * rt2  #191 (line in Coconut source)
        if _coconut.isinstance(p, Dodecagon):  #192 (line in Coconut source)
            return _half  #192 (line in Coconut source)


        raise _coconut.NotImplementedError  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'TilingPoly', "return": 'Q236'})  #183 (line in Coconut source)
    def polySin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """
    polySin :: TilingPoly -> Q236
    """  #183 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        if not _coconut_match_check_4:  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Triangle):  #188 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Triangle, 'Triangle', 0)  #188 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_4 = True  #188 (line in Coconut source)
            if _coconut_match_check_4:  #188 (line in Coconut source)

                return _half * rt3  #188 (line in Coconut source)

        if not _coconut_match_check_4:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Square):  #189 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, Square, 'Square', 0)  #189 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_4 = True  #189 (line in Coconut source)
            if _coconut_match_check_4:  #189 (line in Coconut source)

                return _coconut_tail_call_of(_q236)(1)  #189 (line in Coconut source)

        if not _coconut_match_check_4:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Hexagon):  #190 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Hexagon, 'Hexagon', 0)  #190 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_4 = True  #190 (line in Coconut source)
            if _coconut_match_check_4:  #190 (line in Coconut source)

                return _half * rt3  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Octagon):  #191 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Octagon, 'Octagon', 0)  #191 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_4 = True  #191 (line in Coconut source)
            if _coconut_match_check_4:  #191 (line in Coconut source)

                return _half * rt2  #191 (line in Coconut source)

        if not _coconut_match_check_4:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Dodecagon):  #192 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Dodecagon, 'Dodecagon', 0)  #192 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_4 = True  #192 (line in Coconut source)
            if _coconut_match_check_4:  #192 (line in Coconut source)

                return _half  #192 (line in Coconut source)



        if _coconut_match_check_4 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polySin', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




@_coconut_tco  #195 (line in Coconut source)
def polyRotation(p: TilingPoly, v: Q2) -> Q2:  #195 (line in Coconut source)
    """
    polyRotation :: TilingPoly -> Q2 -> Q2
    -- turns left by the angle inside of a corner
    """  #199 (line in Coconut source)
    _coconut_where_c_0, _coconut_where_s_0 = polyCos(p), polySin(p)  #201 (line in Coconut source)


    return _coconut_tail_call_of(V2)(v.x * _coconut_where_c_0 - v.y * _coconut_where_s_0, v.x * _coconut_where_s_0 + v.y * _coconut_where_c_0)  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyRotation)  #195 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def polyExtRotation(p: TilingPoly, v: Q2) -> Q2:  #204 (line in Coconut source)
    """
    polyExtRotation :: TilingPoly -> Q2 -> Q2
    -- turns right by the angle outside of a corner, as going around the polygon does
    """  #208 (line in Coconut source)
    _coconut_where_c_1, _coconut_where_s_1 = polyCos(p), polySin(p)  #210 (line in Coconut source)


    return _coconut_tail_call_of(V2)(-(v.x * _coconut_where_c_1) - v.y * _coconut_where_s_1, v.x * _coconut_where_s_1 - v.y * _coconut_where_c_1)  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyExtRotation)  #204 (line in Coconut source)


class Tiling(_coconut.NamedTuple("Tiling", [("curConfig", '_coconut.typing.Sequence[TilingPoly]'), ("follow", '_coconut.typing.Callable[[int], Tiling]')])):  #213 (line in Coconut source)
    """
    data Tiling = Tiling {curConfig :: [TilingPoly], follow :: Int -> Tiling}
    -- the polygons around a corner, and what it's like for the corner at the
    --  other end of each of the edges from it
    """  #218 (line in Coconut source)


    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('curConfig', 'follow')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        curConfig: _coconut.typing.Sequence[TilingPoly]  #213 (line in Coconut source)
        follow: _coconut.typing.Callable[[int], Tiling]  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (curConfig, follow,) = _coconut.data_field_getters(2)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('curConfig', 'follow'))  #213 (line in Coconut source)

class Edge(_coconut.NamedTuple("Edge", [("start", 'Q2'), ("end", 'Q2')])):  #221 (line in Coconut source)
    """
    data Edge = Edge Q2 Q2
    """  #224 (line in Coconut source)


    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('start', 'end')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        start: Q2  #221 (line in Coconut source)
        end: Q2  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #221 (line in Coconut source)

def mkEdge(v1: Q2, v2: Q2) -> Edge:  #227 (line in Coconut source)
    """
    mkEdge :: Q2 -> Q2 -> Edge
    -- the same in both directions
    """  #231 (line in Coconut source)
    return Edge(*sorted([v1, v2]))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEdge)  #227 (line in Coconut source)


class Polygon(_coconut.NamedTuple("Polygon", [("polygonVertices", '_coconut.typing.Sequence[Q2]')])):  #235 (line in Coconut source)
    """
    newtype Polygon = Polygon {polygonVertices :: [Q2]}
    -- equal to any other with the same corners
    """  #239 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('polygonVertices',)  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        polygonVertices: _coconut.typing.Sequence[Q2]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (polygonVertices,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #241 (line in Coconut source)
        return (_coconut.isinstance)(other, Polygon) and self._key() == other._key()  #242 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #244 (line in Coconut source)
        return not self == other  #244 (line in Coconut source)


    def __hash__(self) -> int:  #246 (line in Coconut source)
        return hash(self._key())  #246 (line in Coconut source)


    def _key(self) -> T.FrozenSet[Q2]:  #248 (line in Coconut source)
        return frozenset(self.polygonVertices)  #248 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('polygonVertices',))  #248 (line in Coconut source)

def _around(t: Tiling, v: Q2, d: Q2) -> T.List[(_coconut.typing.Tuple[Q2, Polygon])]:  #251 (line in Coconut source)
    """
    The directions of all of the edges at v, and the polygon right of each,
    given the one that the turtle came along.
    """  #255 (line in Coconut source)
    turns = scan(lambda d, p: polyRotation(p, d), t.curConfig, -d)  #256 (line in Coconut source)
    return [(e, _polygon(p, v, e)) for e, p in zip(turns, t.curConfig)]  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #251 (line in Coconut source)


def _polygon(p: TilingPoly, v: Q2, d: Q2) -> Polygon:  #260 (line in Coconut source)
    return Polygon(  #261 (line in Coconut source)
        tuple(  #262 (line in Coconut source)
            scan((_coconut.operator.add), _coconut_iter_getitem(iterate(_coconut_partial(polyExtRotation, p), d), _coconut.slice(None, polySides(p) - 1)), v)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polygon)  #260 (line in Coconut source)


def _tiles(  #268 (line in Coconut source)
    t: Tiling,  #269 (line in Coconut source)
    v: Q2,  #270 (line in Coconut source)
    d: Q2,  #271 (line in Coconut source)
    vPred: _coconut.typing.Callable[[Q2], bool]  #272 (line in Coconut source)
    ) -> T.Iterator[_coconut.Union[Edge, Polygon]]:  #273 (line in Coconut source)
    """All of the edges and polygons from v on, each only once."""  #274 (line in Coconut source)
    corners: T.Set[Q2] = _coconut.set()  #275 (line in Coconut source)
    parts: T.Set[_coconut.Union[Edge, Polygon]] = _coconut.set()  #276 (line in Coconut source)
    todo = [(t, v, d),]  #277 (line in Coconut source)
    while todo:  #278 (line in Coconut source)
        yield from _tiles_at(vPred, corners, parts, todo)  #279 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiles)  #268 (line in Coconut source)


def _tiles_at(  #282 (line in Coconut source)
    vPred: _coconut.typing.Callable[[Q2], bool],  #283 (line in Coconut source)
    corners: T.Set[Q2],  #284 (line in Coconut source)
    parts: T.Set[_coconut.Union[Edge, Polygon]],  #285 (line in Coconut source)
    todo: T.List[(_coconut.typing.Tuple[Tiling, Q2, Q2])]  #286 (line in Coconut source)
    ) -> T.List[_coconut.Union[Edge, Polygon]]:  #287 (line in Coconut source)
    t, v, d = todo.pop()  # NOQA (a stack)  #288 (line in Coconut source)
    if v in corners or not vPred(v):  #289 (line in Coconut source)
        return []  #290 (line in Coconut source)
    corners.add(v)  # NOQA (what's been seen)  #291 (line in Coconut source)
    around = _around(t, v, d)  #292 (line in Coconut source)
    todo.extend(reversed([(t.follow(i), v + e, e) for i, (e, _) in enumerate(around)]))  # NOQA (a stack)  #293 (line in Coconut source)
    edges = [mkEdge(v, v + e) for e, _ in around]  #294 (line in Coconut source)
    found = [x for x in (*edges, *map(_coconut.operator.itemgetter((1)), around)) if x not in parts]  #295 (line in Coconut source)
    parts.update(found)  # NOQA (what's been seen)  #296 (line in Coconut source)
    return found  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiles_at)  #282 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def generateTiling(  #300 (line in Coconut source)
    t: Tiling,  #301 (line in Coconut source)
    v: Q2,  #302 (line in Coconut source)
    d: Q2,  #303 (line in Coconut source)
    vPred: _coconut.typing.Callable[[Q2], bool],  #304 (line in Coconut source)
    e: _coconut.typing.Callable[[Edge], T.Any],  #305 (line in Coconut source)
    p: _coconut.typing.Callable[[Polygon], T.Any]  #306 (line in Coconut source)
    ) -> T.Any:  #307 (line in Coconut source)
    """
    generateTiling
        :: Monoid w => Tiling -> Q2 -> Q2 -> (Q2 -> Bool) -> (Edge -> w) -> (Polygon -> w) -> w
    -- what's done with each edge and polygon of a tiling, from some corner and
    --  the direction of an edge to it, at all of the corners that vPred is True
    --  for and that can be reached over others like that
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([  #315 (line in Coconut source)
        e(x) if (_coconut.isinstance)(x, Edge) else p(x) for x in _tiles(t, v, d, vPred)])  #316 (line in Coconut source)


# the tilings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateTiling)  #300 (line in Coconut source)


def _regular(p: TilingPoly, n: int) -> Tiling:  #323 (line in Coconut source)
    return Tiling((p,) * n, lambda _: _regular(p, n))  #323 (line in Coconut source)


#: t3, t4, t6 :: Tiling
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_regular)  #323 (line in Coconut source)


t3 = _regular(Triangle(), 6)  #327 (line in Coconut source)
t4 = _regular(Square(), 4)  #328 (line in Coconut source)
t6 = _regular(Hexagon(), 3)  #329 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def mk3Tiling(ps: _coconut.typing.Sequence[int]) -> Tiling:  #332 (line in Coconut source)
        """
    mk3Tiling :: [Int] -> Tiling
    -- with three polygons at each corner
    """  #332 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ps,)))  #338 (line in Coconut source)
        if _coconut.isinstance(ps, _coconut.abc.Sequence) and not _coconut.isinstance(ps, (_coconut.str, _coconut.bytes)) and _coconut.len(ps) == 3:  #338 (line in Coconut source)
            a = ps[0]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            b = ps[1]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            c = ps[2]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            return Tiling(  #338 (line in Coconut source)
                tuple(map(polyFromSides, (a, b, c))),  #339 (line in Coconut source)
                lambda i: mk3Tiling([[c, b, a], [a, c, b], [b, a, c]][i % 3]))  #340 (line in Coconut source)
        return error("mk3Tiling may only be called on a list of length 3.")  #342 (line in Coconut source)


#: t4612, t488, t31212, t3636 :: Tiling
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 ps', {"ps": '_coconut.typing.Sequence[int]', "return": 'Tiling'})  #332 (line in Coconut source)
    def mk3Tiling(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """
    mk3Tiling :: [Int] -> Tiling
    -- with three polygons at each corner
    """  #332 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not _coconut_match_check_5:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #338 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 3):  #338 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_33[0]  #338 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_33[1]  #338 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_33[2]  #338 (line in Coconut source)
                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                        _coconut_match_check_5 = True  #338 (line in Coconut source)
            if _coconut_match_check_5:  #338 (line in Coconut source)
                a = _coconut_match_set_name_a  #338 (line in Coconut source)
                b = _coconut_match_set_name_b  #338 (line in Coconut source)
                c = _coconut_match_set_name_c  #338 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #338 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([a, b, c])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)

                return Tiling(  #338 (line in Coconut source)
                    tuple(map(polyFromSides, (a, b, c))),  #339 (line in Coconut source)
                    lambda i: mk3Tiling([[c, b, a], [a, c, b], [b, a, c]][i % 3]))  #340 (line in Coconut source)

        if not _coconut_match_check_5:  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_5 = True  #342 (line in Coconut source)
            if _coconut_match_check_5:  #342 (line in Coconut source)

                return _coconut_tail_call_of(error)("mk3Tiling may only be called on a list of length 3.")  #342 (line in Coconut source)




        if _coconut_match_check_5 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mk3Tiling', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




t4612 = mk3Tiling([4, 6, 12])  #346 (line in Coconut source)
t488 = mk3Tiling([4, 8, 8])  #347 (line in Coconut source)
t31212 = mk3Tiling([3, 12, 12])  #348 (line in Coconut source)


def _t3636(ps: _coconut.typing.Sequence[int]) -> Tiling:  #351 (line in Coconut source)
    return Tiling(tuple(map(polyFromSides, ps)), lambda i: _t3636(ps if i % 2 else ps[::-1]))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_t3636)  #351 (line in Coconut source)


t3636 = _t3636((3, 6, 3, 6))  #355 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def semiregular(ps: _coconut.typing.Sequence[int], trans: _coconut.typing.Sequence[int]) -> Tiling:  #358 (line in Coconut source)
    """
    semiregular :: [Int] -> [Int] -> Tiling
    -- from the polygons around a corner, and for the edge before each of them
    --  which edge it is for the corner at the other end
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_semiregular)(ps, trans, 0)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiregular)  #358 (line in Coconut source)


def _semiregular(ps: _coconut.typing.Sequence[int], trans: _coconut.typing.Sequence[int], i: int) -> Tiling:  #367 (line in Coconut source)
    return Tiling(  #368 (line in Coconut source)
        tuple(map(polyFromSides, rot(i, ps))),  #369 (line in Coconut source)
        lambda j: _semiregular(ps, trans, rot(i, trans)[j]))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_semiregular)  #367 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #374 (line in Coconut source)

def rot(n: int, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #374 (line in Coconut source)
    """
    rot :: (Num a, Eq a) => a -> [t] -> [t]
    -- moves the first n to the end
    """  #378 (line in Coconut source)
    _coconut_where_k_0 = n % max(len(xs), 1)  #380 (line in Coconut source)


    #: t3464, t33434, t33344, t33336L, t33336R :: Tiling
    #: -- the last two are mirror images
    return [*xs[_coconut_where_k_0:], *xs[:_coconut_where_k_0]]  #379 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rot)  #374 (line in Coconut source)


t3464 = semiregular([4, 3, 4, 6], [3, 2, 1, 0])  #385 (line in Coconut source)
t33434 = semiregular([3, 4, 3, 4, 3], [0, 2, 1, 4, 3])  #386 (line in Coconut source)
t33344 = semiregular([4, 3, 3, 3, 4], [0, 4, 2, 3, 1])  #387 (line in Coconut source)
t33336L = semiregular([3, 3, 3, 3, 6], [4, 1, 3, 2, 0])  #388 (line in Coconut source)
t33336R = semiregular([3, 3, 3, 3, 6], [4, 2, 1, 3, 0])  #389 (line in Coconut source)


# drawing them:


@_coconut_tco  #395 (line in Coconut source)
def drawEdge(style: Style, e: Edge) -> QDiagram:  #395 (line in Coconut source)
    """
    drawEdge :: Style V2 n -> Edge -> QDiagram b V2 n Any
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(applyStyle)(style, (_coconut_op_U7e_U7e)(toP2(e.start), toP2(e.end)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawEdge)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def drawPoly(style: _coconut.typing.Callable[[Polygon], Style], p: Polygon) -> QDiagram:  #402 (line in Coconut source)
    """
    drawPoly :: (Polygon -> Style V2 n) -> Polygon -> QDiagram b V2 n Any
    """  #405 (line in Coconut source)
    _coconut_where_points_0 = [toP2(v) for v in p.polygonVertices]  #409 (line in Coconut source)


    return _coconut_tail_call_of(applyStyle)(  #406 (line in Coconut source)
        style(p), trailLike(at(closeTrail(trailFromVertices(_coconut_where_points_0)), _coconut_where_points_0[0])))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawPoly)  #402 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    def polyColor(p: TilingPoly) -> Colour:  #412 (line in Coconut source)
        """
    polyColor :: TilingPoly -> Colour a
    """  #412 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #412 (line in Coconut source)
            if _coconut.isinstance(p, Triangle) or _coconut.isinstance(p, Square) or _coconut.isinstance(p, Hexagon) or _coconut.isinstance(p, Octagon) or _coconut.isinstance(p, Dodecagon):  #412 (line in Coconut source)
                pass  #412 (line in Coconut source)
            else:  #412 (line in Coconut source)
                _coconut.match_must_be_total(p)  #412 (line in Coconut source)
        if _coconut.isinstance(p, Triangle):  #417 (line in Coconut source)
            return yellow  #417 (line in Coconut source)
        if _coconut.isinstance(p, Square):  #418 (line in Coconut source)
            return mediumseagreen  #418 (line in Coconut source)
        if _coconut.isinstance(p, Hexagon):  #419 (line in Coconut source)
            return blueviolet  #419 (line in Coconut source)
        if _coconut.isinstance(p, Octagon):  #420 (line in Coconut source)
            return lightsteelblue  #420 (line in Coconut source)
        if _coconut.isinstance(p, Dodecagon):  #421 (line in Coconut source)
            return cornflowerblue  #421 (line in Coconut source)


        raise _coconut.NotImplementedError  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'TilingPoly', "return": 'Colour'})  #412 (line in Coconut source)
    def polyColor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """
    polyColor :: TilingPoly -> Colour a
    """  #412 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_6:  #417 (line in Coconut source)
            if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Triangle):  #417 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, Triangle, 'Triangle', 0)  #417 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_6 = True  #417 (line in Coconut source)
            if _coconut_match_check_6:  #417 (line in Coconut source)

                return yellow  #417 (line in Coconut source)

        if not _coconut_match_check_6:  #418 (line in Coconut source)
            if _coconut_match_args_len == 1:  #418 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #418 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Square):  #418 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Square, 'Square', 0)  #418 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #418 (line in Coconut source)
                        if not _coconut_match_kwargs:  #418 (line in Coconut source)
                            _coconut_match_check_6 = True  #418 (line in Coconut source)
            if _coconut_match_check_6:  #418 (line in Coconut source)

                return mediumseagreen  #418 (line in Coconut source)

        if not _coconut_match_check_6:  #419 (line in Coconut source)
            if _coconut_match_args_len == 1:  #419 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Hexagon):  #419 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, Hexagon, 'Hexagon', 0)  #419 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_6 = True  #419 (line in Coconut source)
            if _coconut_match_check_6:  #419 (line in Coconut source)

                return blueviolet  #419 (line in Coconut source)

        if not _coconut_match_check_6:  #420 (line in Coconut source)
            if _coconut_match_args_len == 1:  #420 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Octagon):  #420 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Octagon, 'Octagon', 0)  #420 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_6 = True  #420 (line in Coconut source)
            if _coconut_match_check_6:  #420 (line in Coconut source)

                return lightsteelblue  #420 (line in Coconut source)

        if not _coconut_match_check_6:  #421 (line in Coconut source)
            if _coconut_match_args_len == 1:  #421 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #421 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Dodecagon):  #421 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Dodecagon, 'Dodecagon', 0)  #421 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_6 = True  #421 (line in Coconut source)
            if _coconut_match_check_6:  #421 (line in Coconut source)

                return cornflowerblue  #421 (line in Coconut source)



        if _coconut_match_check_6 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polyColor', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




@_coconut_tco  #424 (line in Coconut source)
def drawTiling(t: Tiling, w: float, h: float) -> QDiagram:  #424 (line in Coconut source)
    """
    drawTiling :: Tiling -> n -> n -> QDiagram b V2 n Any
    -- a part of it that's w wide and h high, where every edge has length 1
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(drawTilingStyled)(  #429 (line in Coconut source)
        Style(),  #430 (line in Coconut source)
        lambda p:  #431 (line in Coconut source)
            ((fillColor)(polyColor(polyFromSides(len(p.polygonVertices))),  #434 (line in Coconut source)
            (lineWidth)(none,  #433 (line in Coconut source)
            Style()))),  #432 (line in Coconut source)
        t,  #436 (line in Coconut source)
        w,  #437 (line in Coconut source)
        h)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTiling)  #424 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def drawTilingStyled(  #442 (line in Coconut source)
    eStyle: Style,  #443 (line in Coconut source)
    pStyle: _coconut.typing.Callable[[Polygon], Style],  #444 (line in Coconut source)
    t: Tiling,  #445 (line in Coconut source)
    w: float,  #446 (line in Coconut source)
    h: float  #447 (line in Coconut source)
    ) -> QDiagram:  #448 (line in Coconut source)
    """
    drawTilingStyled
        :: Style V2 n -> (Polygon -> Style V2 n) -> Tiling -> n -> n -> QDiagram b V2 n Any
    """  #452 (line in Coconut source)

    def visible(v: Q2) -> bool:  #454 (line in Coconut source)
        x, y = toV2(v)  #455 (line in Coconut source)
        return abs(x) <= w / 2 and abs(y) <= h / 2  #456 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visible, None, lambda: {"Q2": lambda: Q2, "bool": lambda: bool})  #454 (line in Coconut source)


    zero, one = _q236(0), _q236(1)  #458 (line in Coconut source)
    tiles = list(_tiles(t, V2(zero, zero), V2(one, zero), visible))  #459 (line in Coconut source)
    return _coconut_tail_call_of(withEnvelope)(  #460 (line in Coconut source)
        rect(w, h),  #461 (line in Coconut source)
        mconcat([  #462 (line in Coconut source)
            *(drawEdge(eStyle, x) for x in tiles if (_coconut.isinstance)(x, Edge)),  #463 (line in Coconut source)
            *(drawPoly(pStyle, x) for x in tiles if (_coconut.isinstance)(x, Polygon))]))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawTilingStyled)  #442 (line in Coconut source)


__all__ = [  #469 (line in Coconut source)
    "Dodecagon",  #470 (line in Coconut source)
    "drawEdge",  #471 (line in Coconut source)
    "drawPoly",  #472 (line in Coconut source)
    "drawTiling",  #473 (line in Coconut source)
    "drawTilingStyled",  #474 (line in Coconut source)
    "Edge",  #475 (line in Coconut source)
    "generateTiling",  #476 (line in Coconut source)
    "Hexagon",  #477 (line in Coconut source)
    "mk3Tiling",  #478 (line in Coconut source)
    "mkEdge",  #479 (line in Coconut source)
    "Octagon",  #480 (line in Coconut source)
    "polyColor",  #481 (line in Coconut source)
    "polyCos",  #482 (line in Coconut source)
    "polyExtRotation",  #483 (line in Coconut source)
    "polyFromSides",  #484 (line in Coconut source)
    "Polygon",  #485 (line in Coconut source)
    "polyRotation",  #486 (line in Coconut source)
    "polySides",  #487 (line in Coconut source)
    "polySin",  #488 (line in Coconut source)
    "Q2",  #489 (line in Coconut source)
    "Q236",  #490 (line in Coconut source)
    "rot",  #491 (line in Coconut source)
    "rt2",  #492 (line in Coconut source)
    "rt3",  #493 (line in Coconut source)
    "rt6",  #494 (line in Coconut source)
    "semiregular",  #495 (line in Coconut source)
    "Square",  #496 (line in Coconut source)
    "t3",  #497 (line in Coconut source)
    "t31212",  #498 (line in Coconut source)
    "t33336L",  #499 (line in Coconut source)
    "t33336R",  #500 (line in Coconut source)
    "t33344",  #501 (line in Coconut source)
    "t33434",  #502 (line in Coconut source)
    "t3464",  #503 (line in Coconut source)
    "t3636",  #504 (line in Coconut source)
    "t4",  #505 (line in Coconut source)
    "t4612",  #506 (line in Coconut source)
    "t488",  #507 (line in Coconut source)
    "t6",  #508 (line in Coconut source)
    "Tiling",  #509 (line in Coconut source)
    "TilingPoly",  #510 (line in Coconut source)
    "toFloating",  #511 (line in Coconut source)
    "toP2",  #512 (line in Coconut source)
    "toV2",  #513 (line in Coconut source)
    "Triangle"]  #514 (line in Coconut source)
