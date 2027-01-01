#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3038aac5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Free/Church.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Free.Church (the free package): free monads as functions of how to
run them.

    data Tell(line, next)

    program = F((done, step) => step(Tell("hi", done(()))))

    runF(program, _ => [], tell => [tell.line, *tell.next]) == ["hi"]

In Haskell, this is for speed, since Free's binds take quadratic time when they're
nested to the left. Control.Monad.Free's don't, and its programs can be any
length, where a function that calls itself for each instruction can't be, so
only use F for a program that's written this way to begin with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.Control.Monad.Free import Free  #20 (line in Coconut source)
from prelude.Control.Monad.Free import FreeMonad  #20 (line in Coconut source)
from prelude.Control.Monad.Free import Pure  #20 (line in Coconut source)
import prelude.Control.Monad.Free as _Free  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_F(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('run',)  #24 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]') -> 'F[_coconut.typing.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_F(_coconut.NamedTuple("F", [("run", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class F(_coconut_data_fields_F[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype F f a = F {runF :: forall r. (a -> r) -> (f r -> r) -> r}
    -- a function of what to do with the result, and with an instruction whose
    --  fields for the rest of the program hold what was made of it
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('run',)  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> F[_coconut_typevar_B_0]:  #31 (line in Coconut source)
        return F(lambda done, _: done(x))  #31 (line in Coconut source)


    def __fmap__(  #33 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> F[_coconut_typevar_B_1]:  #34 (line in Coconut source)
        return F(  #33 (line in Coconut source)
            lambda done, step: self.run(_coconut_base_compose(func, (done, 0, False)), step))  #34 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], F[_coconut_typevar_B_2]]) -> F[_coconut_typevar_B_2]:  #37 (line in Coconut source)
        return F(  #38 (line in Coconut source)
            lambda done, step: self.run(  #39 (line in Coconut source)
                (lambda x: ((asTypeOf)(func(x), self)).run(done, step)), step))  #40 (line in Coconut source)


    def __repr__(self) -> str:  #44 (line in Coconut source)
        return "<F>"  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def runF(m: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], step: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #47 (line in Coconut source)
    """
    runF :: F f a -> (a -> r) -> (f r -> r) -> r
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(((asTypeOf)(m, _null)).run)(done, step)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runF)  #47 (line in Coconut source)


_null: F[T.Any] = F.__pure__(())  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


def liftF(fx: T.Any) -> F[T.Any]:  #57 (line in Coconut source)
    """
    liftF :: Functor f => f a -> F f a
    -- the program that runs the single instruction fx
    """  #61 (line in Coconut source)
    return F(lambda done, step: step(fmap(done, fx)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #57 (line in Coconut source)


def wrap(fx: T.Any) -> F[T.Any]:  #65 (line in Coconut source)
    """
    wrap :: Functor f => f (F f a) -> F f a
    """  #68 (line in Coconut source)
    return F(lambda done, step: step(fmap(_coconut_complex_partial(runF, {1: done, 2: step}, 3, ()), fx)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def fromF(m: T.Any) -> FreeMonad[T.Any]:  #72 (line in Coconut source)
    """
    fromF :: MonadFree f m => F f a -> m a
    -- as a Control.Monad.Free program
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(runF)(m, Pure, Free)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromF)  #72 (line in Coconut source)


def toF(m: T.Any) -> F[T.Any]:  #80 (line in Coconut source)
    """
    toF :: Functor f => Free f a -> F f a
    """  #83 (line in Coconut source)
    return F(lambda done, step: _Free.iter(step, fmap(done, m)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toF)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def improve(m: T.Any) -> FreeMonad[T.Any]:  #87 (line in Coconut source)
    """
    improve :: Functor f => (forall m. MonadFree f m => m a) -> Free f a
    -- makes a program that was put together as an F into a FreeMonad
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(fromF)(m)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(improve)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    iter :: (f a -> a) -> F f a -> a
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(runF)(m, ident, alg)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    iterM :: Monad m => (f (m a) -> m a) -> F f a -> m a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(runF)(m, pure, alg)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def foldF(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    foldF :: Monad m => (forall x. f x -> m x) -> F f a -> m a
    -- interprets each instruction with nat, as an action of the monad m
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(runF)(m, pure, (lambda fx: (bind)(nat(fx), ident)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldF)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    retract :: Monad m => F m a -> m a
    -- runs a program whose instructions are themselves actions of a monad
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(foldF)(ident, m)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #117 (line in Coconut source)


def hoistF(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> F[T.Any]:  #125 (line in Coconut source)
    """
    hoistF :: (forall x. f x -> g x) -> F f a -> F g a
    -- translates every instruction with nat
    """  #129 (line in Coconut source)
    return F(lambda done, step: runF(m, done, (_coconut_base_compose(nat, (step, 0, False)))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistF)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def cutoff(n: int, m: T.Any) -> F[T.Any]:  #133 (line in Coconut source)
    """
    cutoff :: Functor f => Integer -> F f a -> F f (Maybe a)
    -- only runs n of its instructions; the result is Nothing if there are more
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(toF)(_Free.cutoff(n, fromF(m)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #133 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "F",  #142 (line in Coconut source)
    "runF",  #143 (line in Coconut source)
    "liftF",  #144 (line in Coconut source)
    "wrap",  #145 (line in Coconut source)
    "fromF",  #146 (line in Coconut source)
    "toF",  #147 (line in Coconut source)
    "improve",  #148 (line in Coconut source)
    "iter",  #149 (line in Coconut source)
    "iterM",  #150 (line in Coconut source)
    "foldF",  #151 (line in Coconut source)
    "retract",  #152 (line in Coconut source)
    "hoistF",  #153 (line in Coconut source)
    "cutoff"]  #154 (line in Coconut source)
