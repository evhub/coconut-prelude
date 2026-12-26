#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa43fa07e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Comonad/Traced/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Traced: the traced comonad, a function from a monoid of
"moves" to values, focused at mempty (the dual of Writer). duplicate
focuses it after each move: trace(m, duplicate(w)) is w moved by m.

The function first gets mempty, Python's placeholder for whichever monoid
it's combined with, so combine moves with mappend (or <>), or resolve the
placeholder with asTypeOf, rather than taking them apart directly.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.Control.Comonad import extract  #14 (line in Coconut source)
from prelude.Control.Comonad import extend  #14 (line in Coconut source)
from prelude.Control.Comonad import liftW2  #14 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import _inside  #15 (line in Coconut source)

M = T.TypeVar("M")  #17 (line in Coconut source)
A = T.TypeVar("A")  #18 (line in Coconut source)
B = T.TypeVar("B")  #19 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Traced(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_M_0], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('runTraced',)  #22 (line in Coconut source)
        def __new__(cls, runTraced: '_coconut.typing.Callable[[_coconut_typevar_M_0], _coconut_typevar_A_0]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def runTraced(self) -> '_coconut.typing.Callable[[_coconut_typevar_M_0], _coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Traced(_coconut.NamedTuple("Traced", [("runTraced", '_coconut.typing.Callable[[_coconut_typevar_M_0], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Traced(_coconut_data_fields_Traced[_coconut_typevar_M_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    newtype Traced m a = Traced {runTraced :: m -> a}
    """  #25 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('runTraced',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        runTraced: _coconut.typing.Callable[[_coconut_typevar_M_0], _coconut_typevar_A_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTraced,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Traced[_coconut_typevar_M_0, _coconut_typevar_B_0]:  #26 (line in Coconut source)
        return Traced(_coconut_forward_compose(self.runTraced, func))  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_A_0:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.runTraced)(mempty)  #28 (line in Coconut source)


    def __duplicate__(self) -> Traced[_coconut_typevar_M_0, Traced[_coconut_typevar_M_0, _coconut_typevar_A_0]]:  #30 (line in Coconut source)
        return Traced(self._after)  #30 (line in Coconut source)


    def _after(self, m: _coconut_typevar_M_0) -> Traced[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #32 (line in Coconut source)
        """self, moved by m."""  #33 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        def _coconut_lambda_0(m2: _coconut_typevar_M_0):  #34 (line in Coconut source)
            return _coconut_tail_call_of(self.runTraced)(mappend(m, m2))  #34 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut_typevar_M_0": lambda: _coconut_typevar_M_0})  #34 (line in Coconut source)



        return Traced((_coconut_lambda_0))  #34 (line in Coconut source)


    def __capply__(self, other: Traced[_coconut_typevar_M_0, T.Any]) -> Traced[_coconut_typevar_M_0, T.Any]:  #36 (line in Coconut source)
        def _coconut_lambda_1(m: _coconut_typevar_M_0):  #37 (line in Coconut source)
            return T.cast(T.Any, self.runTraced(m))(other.runTraced(m))  #37 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_coconut_typevar_M_0": lambda: _coconut_typevar_M_0})  #37 (line in Coconut source)



        return Traced((_coconut_lambda_1))  #37 (line in Coconut source)


    def __repr__(self) -> str:  #39 (line in Coconut source)
        return "Traced(<function>)"  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTraced',))  #39 (line in Coconut source)

class TracedT(_coconut.collections.namedtuple("TracedT", ('runTracedT',))):  #42 (line in Coconut source)
    """
    newtype TracedT m w a = TracedT {runTracedT :: w (m -> a)}
    -- the traced comonad transformer (trace and traces work on it too)
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('runTracedT',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTracedT,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @property  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def runTraced(self) -> _coconut.typing.Callable[[T.Any], T.Any]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(extract)(self.runTracedT)  #48 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> TracedT:  #50 (line in Coconut source)
        return TracedT(  #50 (line in Coconut source)
            fmap(lambda get: _coconut_base_compose(get, (func, 0, False)), self.runTracedT))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __extract__(self) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self.runTraced)(mempty)  #54 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> TracedT:  #56 (line in Coconut source)
        return TracedT(  #57 (line in Coconut source)
            extend(  #58 (line in Coconut source)
                lambda w: (lambda m: func(TracedT(fmap(lambda get: _coconut_base_compose(_coconut_partial(mappend, m), (get, 0, False)), w)))),  #59 (line in Coconut source)
                self.runTracedT))  #60 (line in Coconut source)


    def __capply__(self, other: TracedT) -> TracedT:  #64 (line in Coconut source)
        return TracedT(liftW2(lambda f, x: (lambda m: f(m)(x(m))), self.runTracedT, other.runTracedT))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __lower__(self) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda get: get(mempty), self.runTracedT)  #67 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> TracedT:  #69 (line in Coconut source)
        return TracedT(nat(self.runTracedT))  #69 (line in Coconut source)


    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "TracedT(<...>)"  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTracedT',))  #71 (line in Coconut source)

runTracedT = ((lambda _coconut_obj: _coconut_obj.runTracedT) if TYPE_CHECKING else _coconut.operator.attrgetter("runTracedT"))  #74 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)

def traced(func: _coconut.typing.Callable[[_coconut_typevar_M_1], _coconut_typevar_A_1]) -> Traced[_coconut_typevar_M_1, _coconut_typevar_A_1]:  #77 (line in Coconut source)
    """
    traced :: (m -> a) -> Traced m a
    """  #80 (line in Coconut source)
    return Traced(func)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traced)  #77 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

def runTraced(w: Traced[_coconut_typevar_M_2, _coconut_typevar_A_2]) -> (_coconut.typing.Callable[[_coconut_typevar_M_2], _coconut_typevar_A_2]):  #84 (line in Coconut source)
    """
    runTraced :: Traced m a -> m -> a
    """  #87 (line in Coconut source)
    return w.runTraced  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTraced)  #84 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #91 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)
    @_coconut.typing.overload  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def trace(m: _coconut_typevar_M_3, w: Traced[_coconut_typevar_M_3, _coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #91 (line in Coconut source)
        """
    trace :: ComonadTraced m w => m -> w a -> a
    -- the value after the move m, in a Traced, or in one inside other comonad
    --  transformers
    """  #91 (line in Coconut source)

        return _inside("runTraced", w).runTraced(m)  #99 (line in Coconut source)


    @_coconut.typing.overload  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def trace(m: T.Any, w: T.Any) -> T.Any:  #91 (line in Coconut source)
        """
    trace :: ComonadTraced m w => m -> w a -> a
    -- the value after the move m, in a Traced, or in one inside other comonad
    --  transformers
    """  #91 (line in Coconut source)

        return _inside("runTraced", w).runTraced(m)  #99 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def trace(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    trace :: ComonadTraced m w => m -> w a -> a
    -- the value after the move m, in a Traced, or in one inside other comonad
    --  transformers
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 m, w')  #91 (line in Coconut source)
    def trace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    trace :: ComonadTraced m w => m -> w a -> a
    -- the value after the move m, in a Traced, or in one inside other comonad
    --  transformers
    """  #91 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #99 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0  #99 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                m = _coconut_match_set_name_m  #99 (line in Coconut source)
                w = _coconut_match_set_name_w  #99 (line in Coconut source)

                return _coconut_tail_call_of(_inside("runTraced", w).runTraced)(m)  #99 (line in Coconut source)



        if _coconut_match_check_0 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def trace[M, A]', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def traces(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    traces :: ComonadTraced m w => (a -> m) -> w a -> a
    -- the value after the move that func computes from the value in focus
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(trace)(func(extract(w)), w)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traces)  #102 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #110 (line in Coconut source)

def listen(w: Traced[_coconut_typevar_M_4, _coconut_typevar_A_4]) -> Traced[_coconut_typevar_M_4, (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_M_4])]:  #110 (line in Coconut source)
    """
    listen :: Traced m a -> Traced m (a, m)
    """  #113 (line in Coconut source)
    def _coconut_lambda_2(m: _coconut_typevar_M_4):  #114 (line in Coconut source)
        return (w.runTraced(m), m)  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"_coconut_typevar_M_4": lambda: _coconut_typevar_M_4})  #114 (line in Coconut source)



    return Traced((_coconut_lambda_2))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #110 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #117 (line in Coconut source)

def listens(func: _coconut.typing.Callable[[_coconut_typevar_M_5], _coconut_typevar_B_1], w: Traced[_coconut_typevar_M_5, _coconut_typevar_A_5]) -> Traced[_coconut_typevar_M_5, (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_1])]:  #117 (line in Coconut source)
    """
    listens :: (m -> b) -> Traced m a -> Traced m (a, b)
    """  #120 (line in Coconut source)
    def _coconut_lambda_3(m: _coconut_typevar_M_5):  #121 (line in Coconut source)
        return (w.runTraced(m), func(m))  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"_coconut_typevar_M_5": lambda: _coconut_typevar_M_5})  #121 (line in Coconut source)



    return Traced((_coconut_lambda_3))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #117 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #124 (line in Coconut source)

def censor(func: _coconut.typing.Callable[[_coconut_typevar_M_6], _coconut_typevar_M_6], w: Traced[_coconut_typevar_M_6, _coconut_typevar_A_6]) -> Traced[_coconut_typevar_M_6, _coconut_typevar_A_6]:  #124 (line in Coconut source)
    """
    censor :: (m -> m) -> Traced m a -> Traced m a
    -- transforms each move before it's made
    """  #128 (line in Coconut source)
    return Traced(_coconut_forward_compose(func, w.runTraced))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #124 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "Traced",  #133 (line in Coconut source)
    "traced",  #134 (line in Coconut source)
    "runTraced",  #135 (line in Coconut source)
    "trace",  #136 (line in Coconut source)
    "traces",  #137 (line in Coconut source)
    "listen",  #138 (line in Coconut source)
    "listens",  #139 (line in Coconut source)
    "censor",  #140 (line in Coconut source)
    "TracedT",  #141 (line in Coconut source)
    "runTracedT"]  #142 (line in Coconut source)
