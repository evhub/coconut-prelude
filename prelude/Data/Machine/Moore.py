#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1fe06f80

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Machine/Moore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Moore: Moore machines, which have a value, and change with each
input.

    total = unfoldMoore(n => (n, (+)$(n)), 0)

    run(source([1, 2, 3]) ~> auto(total)) == [0, 1, 3, 6]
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #13 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #13 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #14 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #14 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #14 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Moore(_coconut.typing.Tuple['_coconut_typevar_B_0', '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __match_args__ = ('value', 'step')  #17 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_B_0', step: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def value(self) -> '_coconut_typevar_B_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Moore(_coconut.NamedTuple("Moore", [("value", '_coconut_typevar_B_0'), ("step", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Moore(_coconut_data_fields_Moore[_coconut_typevar_A_0, _coconut_typevar_B_0], Monadic[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
    """
    data Moore a b = Moore b (a -> Moore a b)
    -- a Monad, a Comonad, and a Profunctor
    """  #21 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('value', 'step')  #17 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        value: _coconut_typevar_B_0  #17 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, step,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #17 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #17 (line in Coconut source)
        __iter_getitem__ = None  #17 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_0) -> Moore[T.Any, _coconut_typevar_C_0]:  #24 (line in Coconut source)
        return Moore(x, lambda _: Moore.__pure__(x))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_1]) -> Moore[_coconut_typevar_A_0, _coconut_typevar_C_1]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(ident, func)  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __ap__(self, other: Moore[_coconut_typevar_A_0, T.Any]) -> Moore[_coconut_typevar_A_0, T.Any]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #28 (line in Coconut source)
            (lambda f, x: f(x)), other)  #29 (line in Coconut source)


    def _with(  #32 (line in Coconut source)
        self,  #33 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #34 (line in Coconut source)
        other: Moore[_coconut_typevar_A_0, T.Any]  #35 (line in Coconut source)
        ) -> Moore[_coconut_typevar_A_0, T.Any]:  #36 (line in Coconut source)
        return Moore(  #37 (line in Coconut source)
            func(self.value, other.value), lambda x: self.step(x)._with(func, other.step(x)))  #38 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __bind__(  #41 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], Moore[_coconut_typevar_A_0, _coconut_typevar_C_2]]) -> Moore[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(  #41 (line in Coconut source)
            self.__fmap__(func))  #42 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Moore[T.Any, T.Any]:  #45 (line in Coconut source)
        return Moore(g(self.value), lambda x: self.step(f(x)).__dimap__(f, g))  #46 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_B_0:  #48 (line in Coconut source)
        return self.value  #48 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Moore[_coconut_typevar_A_0, _coconut_typevar_B_0]], _coconut_typevar_C_3]) -> Moore[_coconut_typevar_A_0, _coconut_typevar_C_3]:  #50 (line in Coconut source)
        return Moore(  #50 (line in Coconut source)
            func(self), lambda x: self.step(x).__extend__(func))  #51 (line in Coconut source)


    def __cosieve__(self, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> _coconut_typevar_B_0:  #54 (line in Coconut source)
        return reduce(lambda m, x: m.step(x), xs, self).value  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __cotabulate__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Moore[T.Any, T.Any]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_tabulated)(  #57 (line in Coconut source)
            func, [])  #58 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __closed__(self) -> Moore[T.Any, T.Any]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(Moore.__cotabulate__)(lambda funcs: lambda x: self.__cosieve__([func(x) for func in funcs]))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(  #64 (line in Coconut source)
        self,  #65 (line in Coconut source)
        other: Moore[T.Any, T.Any]  #66 (line in Coconut source)
        ) -> Moore[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(mappend, other)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __mempty__() -> Moore[T.Any, T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Moore.__pure__)(mempty)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __auto__(self) -> MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(self.value, Await(lambda x: self.step(x).__auto__(), Refl, stopped))  #73 (line in Coconut source)


    def __repr__(self) -> str:  #75 (line in Coconut source)
        return f"Moore({self.value!r}, ...)"  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'step'))  #75 (line in Coconut source)

def _joined(m: Moore[T.Any, T.Any]) -> Moore[T.Any, T.Any]:  #78 (line in Coconut source)
    """The value of each machine that m has, after all of the inputs so far."""  #79 (line in Coconut source)
    return Moore(m.value.value, lambda x: _joined(fmap(lambda inner: inner.step(x), m.step(x))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #78 (line in Coconut source)


def _tabulated(func: _coconut.typing.Callable[[T.Any], T.Any], before: T.List[T.Any]) -> Moore[T.Any, T.Any]:  #83 (line in Coconut source)
    return Moore(func(before), lambda x: _tabulated(func, [*before, x]))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tabulated)  #83 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #87 (line in Coconut source)

def unfoldMoore(func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_B_1, _coconut.typing.Callable[[T.Any], _coconut_typevar_S_0]])], state: _coconut_typevar_S_0) -> Moore[T.Any, _coconut_typevar_B_1]:  #87 (line in Coconut source)
    """
    unfoldMoore :: (s -> (b, a -> s)) -> s -> Moore a b
    """  #90 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_step_0 = func(state)  #92 (line in Coconut source)


    #: logMoore :: Monoid m => Moore m m
    #: -- everything it has been given, put together
    return Moore(_coconut_where_x_0, _coconut_base_compose(_coconut_where_step_0, (_coconut_partial(unfoldMoore, func), 0, False)))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldMoore)  #87 (line in Coconut source)


logMoore: Moore[T.Any, T.Any] = unfoldMoore((lambda x: (x, lambda y: (mappend)(x, y))), mempty)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


__all__ = [  #100 (line in Coconut source)
    "Moore",  #101 (line in Coconut source)
    "unfoldMoore",  #102 (line in Coconut source)
    "logMoore"]  #103 (line in Coconut source)
