#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca2943dd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Apollonian.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Apollonian (the diagrams-contrib package): circles that touch
each other, with more in every gap between them, by way of Descartes's theorem.

    apollonianGasket(0.01, 2, 2, 2)   # inside and around three circles of the same size

A circle is its bend (one divided by its radius, and negative if everything
else is inside of it) and the product of its bend and its center, as a complex
number, since the same equations hold for both.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import mconcat  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.Data.Colour import transparent  #16 (line in Coconut source)
from prelude.Data.Tree import Node  #17 (line in Coconut source)
from prelude.Data.Tree import preorder  #17 (line in Coconut source)
from prelude.Data.Tree import unfoldTree  #17 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #18 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #19 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fillColor  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Ellipse import circle  #21 (line in Coconut source)
from prelude.Linear.Affine import P  #22 (line in Coconut source)
from prelude.Linear.Affine import Point  #22 (line in Coconut source)
from prelude.Linear.V2 import V2  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.data_ops, _coconut.NamedTuple("Circle", [("bend", 'float'), ("cb", 'complex')])):  #26 (line in Coconut source)
        pass  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_data_fields_Circle = _coconut.NamedTuple("Circle", [("bend", 'float'), ("cb", 'complex')])  #26 (line in Coconut source)
class Circle(_coconut_data_fields_Circle):  #26 (line in Coconut source)
    """
    data Circle n = Circle {bend :: n, cb :: Complex n}
    -- where arithmetic is done on both parts
    """  #30 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('bend', 'cb')  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        bend: float  #26 (line in Coconut source)
        cb: complex  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bend, cb,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __add__(self, other: T.Any) -> Circle:  #32 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), self, other)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __radd__(self, other: T.Any) -> Circle:  #34 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), other, self)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __sub__(self, other: T.Any) -> Circle:  #36 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), self, other)  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Circle:  #38 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), self, other)  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> Circle:  #40 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), other, self)  #40 (line in Coconut source)


    def __neg__(self) -> Circle:  #42 (line in Coconut source)
        return Circle(-self.bend, -self.cb)  #42 (line in Coconut source)


    def __pow__(self, power: float) -> Circle:  #44 (line in Coconut source)
        return Circle(  #44 (line in Coconut source)
            self.bend**power, complex(self.cb)**power)  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bend', 'cb'))  #44 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    def _parts(x: T.Any) -> (_coconut.typing.Tuple[float, complex]):  #49 (line in Coconut source)

        if _coconut.isinstance(x, Circle):  #51 (line in Coconut source)
            b = x.bend  #51 (line in Coconut source)
            c = x.cb  #51 (line in Coconut source)
            return (b, c)  #51 (line in Coconut source)
        n = x  #52 (line in Coconut source)
        return (n, n)  #52 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": '(_coconut.typing.Tuple[float, complex])'})  #49 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Circle):  #51 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Circle and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Circle, 'Circle', 2)  #51 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_1[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                b = _coconut_match_set_name_b  #51 (line in Coconut source)
                c = _coconut_match_set_name_c  #51 (line in Coconut source)

                return (b, c)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #52 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                n = _coconut_match_set_name_n  #52 (line in Coconut source)

                return (n, n)  #52 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> Circle:  #55 (line in Coconut source)
    return Circle(*map(func, _parts(x), _parts(y)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #55 (line in Coconut source)


def mkCircle(r: float, p: Point) -> Circle:  #59 (line in Coconut source)
    """
    mkCircle :: n -> P2 n -> Circle n
    -- from a radius, which is negative for a circle that's around the others, and a center
    """  #63 (line in Coconut source)
    return Circle(1 / r, complex(p.unP.x, p.unP.y) / r)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCircle)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def center(c: Circle) -> Point:  #67 (line in Coconut source)
    """
    center :: Circle n -> P2 n
    """  #70 (line in Coconut source)
    _coconut_where_middle_0 = c.cb / c.bend  #72 (line in Coconut source)


    return _coconut_tail_call_of(P)(V2(_coconut_where_middle_0.real, _coconut_where_middle_0.imag))  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #67 (line in Coconut source)


def radius(c: Circle) -> float:  #75 (line in Coconut source)
    """
    radius :: Circle n -> n
    """  #78 (line in Coconut source)
    return abs(1 / c.bend)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radius)  #75 (line in Coconut source)


def descartes(xs: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #82 (line in Coconut source)
    """
    descartes :: Floating n => [n] -> [n]
    -- the bends of the two circles that touch three others, or the circles themselves
    """  #86 (line in Coconut source)
    if len(xs) != 3:  #87 (line in Coconut source)
        error("descartes must be called on a list of length 3")  #88 (line in Coconut source)
    b1, b2, b3 = xs  #89 (line in Coconut source)
    r = 2 * (b1 * b2 + b1 * b3 + b2 * b3)**0.5  #90 (line in Coconut source)
    s = b1 + b2 + b3  #91 (line in Coconut source)
    return [r + s, s - r]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descartes)  #82 (line in Coconut source)


def other(xs: _coconut.typing.Sequence[T.Any], x: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    other :: Num n => [n] -> n -> n
    -- of the two circles that touch the three in xs, the one that isn't x
    """  #99 (line in Coconut source)
    return reduce((_coconut.operator.add), xs) * 2 - x  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(other)  #95 (line in Coconut source)


def initialConfig(b1: float, b2: float, b3: float) -> T.List[Circle]:  #103 (line in Coconut source)
    """
    initialConfig :: n -> n -> n -> [Circle n]
    -- four circles that touch, with three of their bends
    """  #107 (line in Coconut source)
    a, b, c = 1 / b1 + 1 / b2, 1 / b1 + 1 / b3, 1 / b2 + 1 / b3  #108 (line in Coconut source)
    x = (b * b + a * a - c * c) / (2 * a)  #109 (line in Coconut source)
    y = (b * b - x * x)**0.5  #110 (line in Coconut source)
    cs = [Circle(b1, 0), Circle(b2, b2 / b1 + 1), Circle(b3, complex(b3 * x, b3 * y))]  #111 (line in Coconut source)
    return [*cs, descartes(cs)[0]]  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialConfig)  #103 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    class _coconut_data_fields_KissingSet(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __match_args__ = ('selected', 'others')  #115 (line in Coconut source)
        def __new__(cls, selected: '_coconut_typevar_A_0', others: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #115 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def selected(self) -> '_coconut_typevar_A_0':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def others(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    class _coconut_data_fields_KissingSet(_coconut.NamedTuple("KissingSet", [("selected", '_coconut_typevar_A_0'), ("others", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
class KissingSet(_coconut_data_fields_KissingSet[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
    """
    data KissingSet n = KS {selected :: n, others :: [n]}
    -- four circles that touch each other, one of which is special
    """  #119 (line in Coconut source)


    #: KS :: n -> [n] -> KissingSet n
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('selected', 'others')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        selected: _coconut_typevar_A_0  #115 (line in Coconut source)
        others: _coconut.typing.Sequence[_coconut_typevar_A_0]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selected, others,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selected', 'others'))  #115 (line in Coconut source)

KS = KissingSet  #123 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #126 (line in Coconut source)

def kissingSets(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.List[KissingSet[_coconut_typevar_A_1]]:  #126 (line in Coconut source)
    """
    kissingSets :: [n] -> [KissingSet n]
    -- each way to choose one
    """  #130 (line in Coconut source)
    return [KissingSet(x, [*xs[:i], *xs[i + 1:]]) for i, x in enumerate(xs)]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kissingSets)  #126 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #134 (line in Coconut source)

def flipSelected(x: KissingSet[_coconut_typevar_A_2]) -> KissingSet[_coconut_typevar_A_2]:  #134 (line in Coconut source)
    """
    flipSelected :: Num n => KissingSet n -> KissingSet n
    -- changes the selected circle for the other that touches the rest
    """  #138 (line in Coconut source)
    return KissingSet(other(x.others, x.selected), x.others)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipSelected)  #134 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #142 (line in Coconut source)

def selectOthers(x: KissingSet[_coconut_typevar_A_3]) -> T.List[KissingSet[_coconut_typevar_A_3]]:  #142 (line in Coconut source)
    """
    selectOthers :: KissingSet n -> [KissingSet n]
    """  #145 (line in Coconut source)
    return [KissingSet(y.selected, [x.selected, *y.others]) for y in kissingSets(x.others)]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectOthers)  #142 (line in Coconut source)


def apollonian(thresh: float, cs: _coconut.typing.Sequence[Circle]) -> T.List[Circle]:  #149 (line in Coconut source)
    """
    apollonian :: n -> [Circle n] -> [Circle n]
    -- four circles, and all of those in between whose radius is at least thresh
    """  #153 (line in Coconut source)
    return [  #154 (line in Coconut source)
        *cs, *(  #155 (line in Coconut source)
            node.rootLabel  #157 (line in Coconut source)
            for start in kissingSets(cs)  #158 (line in Coconut source)
            if radius(flipSelected(start).selected) >= thresh  #159 (line in Coconut source)
            for node in preorder(  #160 (line in Coconut source)
                unfoldTree(  #161 (line in Coconut source)
                    lambda x: (  #162 (line in Coconut source)
                        x.selected, [  #163 (line in Coconut source)
                            y  #165 (line in Coconut source)
                            for y in map(flipSelected, selectOthers(x))  #166 (line in Coconut source)
                            if radius(y.selected) >= thresh]),  #167 (line in Coconut source)
                    flipSelected(start))))]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apollonian)  #149 (line in Coconut source)


def apollonianTrees(cs: _coconut.typing.Sequence[Circle], depth: int) -> T.List[Node[KissingSet[Circle]]]:  #177 (line in Coconut source)
    """
    apollonianTrees :: [Circle n] -> [Tree (KissingSet (Circle n))]
    -- the circles in each of the gaps between four, and those in the gaps
    --  around them, to some depth (Haskell's trees go on forever)
    """  #182 (line in Coconut source)
    return [apollonianTree(flipSelected(x), depth) for x in kissingSets(cs)]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apollonianTrees)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def apollonianTree(start: KissingSet[Circle], depth: int) -> Node[KissingSet[Circle]]:  #186 (line in Coconut source)
    """
    apollonianTree :: KissingSet (Circle n) -> Tree (KissingSet (Circle n))
    """  #189 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_lambda_0 = (  #193 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #192 (line in Coconut source)
                    x,  #193 (line in Coconut source)
                    [(flipSelected(y), left - 1) for y in selectOthers(x)] if left else [])) for  #194 (line in Coconut source)
                [x, left] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #192 (line in Coconut source)
    else:  #190 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #190 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #190 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #190 (line in Coconut source)
                x = _coconut.unmatched  #190 (line in Coconut source)
                left = _coconut.unmatched  #190 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, left))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #190 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, left))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #190 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_temp_3[1]  #190 (line in Coconut source)
            if _coconut_match_kwargs:  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, left))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            x = _coconut_match_set_name_x  #190 (line in Coconut source)
            left = _coconut_match_set_name_left  #190 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #190 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)
            return (x,  #193 (line in Coconut source)
                        [(flipSelected(y), left - 1) for y in selectOthers(x)] if left else [])  #194 (line in Coconut source)

    return _coconut_tail_call_of(unfoldTree)(  #190 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((  #192 (line in Coconut source)
                x,  #193 (line in Coconut source)
                [(flipSelected(y), left - 1) for y in selectOthers(x)] if left else [])) for  #194 (line in Coconut source)
            [x, left] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #192 (line in Coconut source)
        (start, depth))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apollonianTree)  #186 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def drawCircle(c: Circle) -> QDiagram:  #201 (line in Coconut source)
    """
    drawCircle :: Circle n -> QDiagram b V2 n Any
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of((fillColor))(transparent,  #205 (line in Coconut source)
        (moveTo)(center(c),  #207 (line in Coconut source)
        circle(radius(c))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawCircle)  #201 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def drawGasket(cs: _coconut.typing.Iterable[Circle]) -> QDiagram:  #212 (line in Coconut source)
    """
    drawGasket :: [Circle n] -> QDiagram b V2 n Any
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([drawCircle(c) for c in cs])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawGasket)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def apollonianGasket(thresh: float, b1: float, b2: float, b3: float) -> QDiagram:  #219 (line in Coconut source)
    """
    apollonianGasket :: n -> n -> n -> n -> QDiagram b V2 n Any
    -- with the smallest radius that's drawn, and the bends of three circles
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(drawGasket)(apollonian(thresh, initialConfig(b1, b2, b3)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apollonianGasket)  #219 (line in Coconut source)


__all__ = [  #227 (line in Coconut source)
    "apollonian",  #228 (line in Coconut source)
    "apollonianGasket",  #229 (line in Coconut source)
    "apollonianTree",  #230 (line in Coconut source)
    "apollonianTrees",  #231 (line in Coconut source)
    "center",  #232 (line in Coconut source)
    "Circle",  #233 (line in Coconut source)
    "descartes",  #234 (line in Coconut source)
    "drawCircle",  #235 (line in Coconut source)
    "drawGasket",  #236 (line in Coconut source)
    "flipSelected",  #237 (line in Coconut source)
    "initialConfig",  #238 (line in Coconut source)
    "KissingSet",  #239 (line in Coconut source)
    "kissingSets",  #240 (line in Coconut source)
    "KS",  #241 (line in Coconut source)
    "mkCircle",  #242 (line in Coconut source)
    "other",  #243 (line in Coconut source)
    "radius",  #244 (line in Coconut source)
    "selectOthers"]  #245 (line in Coconut source)
