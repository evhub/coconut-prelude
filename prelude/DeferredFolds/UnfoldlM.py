#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3d56e36

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/DeferredFolds/UnfoldlM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DeferredFolds.UnfoldlM (the deferred-folds package): something that can be
folded over from the left with actions, given as the function that does it.

    fromTVar = tVarValue(tvar) <|> foldable([1, 2, 3])
    foldlM_((acc, x) => pure(acc + x), 0, fromTVar)  # an STM

foldlM_ is Haskell's foldlM'. This module is meant to be imported qualified.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.foldable import foldlM as _foldlM  #14 (line in Coconut source)
from prelude.Control.Foldl import Fold  #15 (line in Coconut source)
from prelude.Control.Foldl import FoldM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #16 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #17 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #17 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_UnfoldlM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any], T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('run',)  #20 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any], T.Any], T.Any]') -> 'UnfoldlM[_coconut.typing.Any, _coconut_typevar_A_0]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any], T.Any], T.Any]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_UnfoldlM(_coconut.NamedTuple("UnfoldlM", [("run", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any], T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class UnfoldlM(_coconut_data_fields_UnfoldlM[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    newtype UnfoldlM m a = UnfoldlM (forall x. (x -> a -> m x) -> x -> m x)
    """  #23 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('run',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any], T.Any], T.Any]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> UnfoldlM[T.Any, _coconut_typevar_B_0]:  #26 (line in Coconut source)
        return UnfoldlM(lambda step, acc: step(acc, x))  #26 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> UnfoldlM[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #28 (line in Coconut source)
        return UnfoldlM(lambda step, acc: self.run(lambda acc_, x: step(acc_, func(x)), acc))  #29 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], UnfoldlM[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> UnfoldlM[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #31 (line in Coconut source)
        return UnfoldlM(lambda step, acc: self.run(lambda acc_, x: _run(func(x), step, acc_), acc))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __empty__() -> UnfoldlM[T.Any, T.Any]:  #35 (line in Coconut source)
        return UnfoldlM(lambda _, acc: pure(acc))  #35 (line in Coconut source)


    def __alt__(self, other: UnfoldlM[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> UnfoldlM[_coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #37 (line in Coconut source)
        return UnfoldlM(lambda step, acc: (bind)(self.run(step, acc), _coconut_partial(_run, other, step)))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __mempty__() -> UnfoldlM[T.Any, T.Any]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(UnfoldlM.__empty__)()  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __mappend__(  #43 (line in Coconut source)
        self,  #44 (line in Coconut source)
        other: UnfoldlM[_coconut_typevar_M_0, T.Any]  #45 (line in Coconut source)
        ) -> UnfoldlM[_coconut_typevar_M_0, T.Any]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __lift__(m: T.Any) -> UnfoldlM[T.Any, T.Any]:  #49 (line in Coconut source)
        return UnfoldlM(  #49 (line in Coconut source)
            lambda step, acc: (bind)(m, _coconut_partial(step, acc)))  #50 (line in Coconut source)

    # (an UnfoldlM Identity is Foldable, but which monad it's in can't be told from the type)

    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #54 (line in Coconut source)
        return ((list)((unfold)(lambda rest: (rest[0], rest[1]) if rest else None,  #56 (line in Coconut source)
            runIdentity(  #54 (line in Coconut source)
            (asTypeOf)(_run(self, lambda acc, x: Identity((x, acc)), ()), Identity(()))))))[_coconut.slice(None, None,  #55 (line in Coconut source)
            -1)]  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<UnfoldlM>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _run(xs: T.Any, step: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> T.Any:  #61 (line in Coconut source)
    return _coconut_tail_call_of(((asTypeOf)(xs, _nothing)).run)(step, acc)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #61 (line in Coconut source)


_nothing: UnfoldlM[T.Any, T.Any] = UnfoldlM.__empty__()  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def null(xs: UnfoldlM[T.Any, T.Any]) -> T.Any:  #68 (line in Coconut source)
    """
    null :: Monad m => UnfoldlM m input -> m Bool
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_run)(xs, lambda _, _x: pure(False), True)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def foldlM_(  #75 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #76 (line in Coconut source)
    acc: T.Any,  #77 (line in Coconut source)
    xs: UnfoldlM[T.Any, T.Any]  #78 (line in Coconut source)
    ) -> T.Any:  #79 (line in Coconut source)
    """
    foldlM' :: Monad m => (output -> input -> m output) -> output -> UnfoldlM m input -> m output
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_run)(xs, step, acc)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM_)  #75 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: UnfoldlM[T.Any, T.Any]) -> T.Any:  #86 (line in Coconut source)
    """
    mapM_ :: Monad m => (input -> m ()) -> UnfoldlM m input -> m ()
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_run)(xs, lambda _, x: func(x), ())  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def forM_(xs: UnfoldlM[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #93 (line in Coconut source)
    """
    forM_ :: Monad m => UnfoldlM m input -> (input -> m ()) -> m ()
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def fold(f: Fold[T.Any, T.Any], xs: UnfoldlM[T.Any, T.Any]) -> T.Any:  #100 (line in Coconut source)
    """
    fold :: Fold input output -> UnfoldlM Identity input -> output
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(  #104 (line in Coconut source)
        runIdentity(  #105 (line in Coconut source)
            (asTypeOf)(  #107 (line in Coconut source)
            _run(xs, lambda acc, x: Identity(f.step(acc, x)), f.begin),  #106 (line in Coconut source)
            Identity(()))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #100 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], xs: UnfoldlM[T.Any, T.Any]) -> T.Any:  #112 (line in Coconut source)
    """
    foldM :: Monad m => FoldM m input output -> UnfoldlM m input -> m output
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(f.begin, _coconut_partial(_run, xs, f.step)), f.done)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #112 (line in Coconut source)


def mapFoldMInput(  #119 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #120 (line in Coconut source)
    xs: UnfoldlM[T.Any, T.Any]  #121 (line in Coconut source)
    ) -> UnfoldlM[T.Any, T.Any]:  #122 (line in Coconut source)
    """
    mapFoldMInput :: Monad m => (forall x. FoldM m b x -> FoldM m a x) -> UnfoldlM m a -> UnfoldlM m b
    """  #125 (line in Coconut source)
    return UnfoldlM(lambda step, acc: foldM(func(FoldM(step, pure(acc), pure)), xs))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFoldMInput)  #119 (line in Coconut source)


def foldable(xs: T.Any) -> UnfoldlM[T.Any, T.Any]:  #129 (line in Coconut source)
    """
    foldable :: (Monad m, Foldable foldable) => foldable a -> UnfoldlM m a
    """  #132 (line in Coconut source)
    return UnfoldlM(lambda step, acc: _foldlM(step, acc, xs))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldable)  #129 (line in Coconut source)


def foldlRunner(run: T.Any) -> UnfoldlM[T.Any, T.Any]:  #136 (line in Coconut source)
    """
    foldlRunner :: Monad m => (forall x. (x -> a -> x) -> x -> x) -> UnfoldlM m a
    """  #139 (line in Coconut source)
    return UnfoldlM(lambda step, acc: run(lambda m, x: (bind)(m, _coconut_complex_partial(step, {1: x}, 2, ())), pure(acc)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlRunner)  #136 (line in Coconut source)


def foldrRunner(run: T.Any) -> UnfoldlM[T.Any, T.Any]:  #143 (line in Coconut source)
    """
    foldrRunner :: Monad m => (forall x. (a -> x -> x) -> x -> x) -> UnfoldlM m a
    """  #146 (line in Coconut source)
    return UnfoldlM(  #147 (line in Coconut source)
        lambda step, acc: run(lambda x, cont: (lambda acc_: (bind)(step(acc_, x), cont)), pure)(acc))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrRunner)  #143 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: UnfoldlM[T.Any, T.Any]) -> UnfoldlM[T.Any, T.Any]:  #152 (line in Coconut source)
    """
    filter :: Monad m => (a -> m Bool) -> UnfoldlM m a -> UnfoldlM m a
    """  #155 (line in Coconut source)
    return UnfoldlM(lambda step, acc: (  #156 (line in Coconut source)
        _run(  #157 (line in Coconut source)
            xs,  #158 (line in Coconut source)
            lambda acc_, x: (bind)(pred(x), (lambda b: step(acc_, x) if b else pure(acc_))),  #159 (line in Coconut source)
            acc)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #152 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def intsInRange(start: int, end: int) -> UnfoldlM[T.Any, int]:  #165 (line in Coconut source)
    """
    intsInRange :: Monad m => Int -> Int -> UnfoldlM m Int
    -- from start to end, which is included
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(foldable)(range(start, end + 1))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intsInRange)  #165 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #173 (line in Coconut source)

def tVarValue(tvar: TVar[_coconut_typevar_A_1]) -> UnfoldlM[T.Any, _coconut_typevar_A_1]:  #173 (line in Coconut source)
    """
    tVarValue :: TVar a -> UnfoldlM STM a
    """  #176 (line in Coconut source)
    return UnfoldlM(lambda step, acc: (bind)(readTVar(tvar), _coconut_partial(step, acc)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tVarValue)  #173 (line in Coconut source)


def hoist(  #180 (line in Coconut source)
    there: _coconut.typing.Callable[[T.Any], T.Any],  #181 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #182 (line in Coconut source)
    xs: UnfoldlM[T.Any, T.Any]  #183 (line in Coconut source)
    ) -> UnfoldlM[T.Any, T.Any]:  #184 (line in Coconut source)
    """
    hoist :: (forall a. m a -> n a) -> (forall a. n a -> m a) -> UnfoldlM m a -> UnfoldlM n a
    """  #187 (line in Coconut source)
    return UnfoldlM(lambda step, acc: there(_run(xs, lambda acc_, x: back(step(acc_, x)), acc)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #180 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def byteStringBytes(b: bytes) -> UnfoldlM[T.Any, int]:  #191 (line in Coconut source)
    """
    byteStringBytes :: ByteString -> UnfoldlM IO Word8
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(foldable)(list(b))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringBytes)  #191 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "foldlM_",  #199 (line in Coconut source)
    "UnfoldlM",  #200 (line in Coconut source)
    "null",  #201 (line in Coconut source)
    "mapM_",  #202 (line in Coconut source)
    "forM_",  #203 (line in Coconut source)
    "fold",  #204 (line in Coconut source)
    "foldM",  #205 (line in Coconut source)
    "mapFoldMInput",  #206 (line in Coconut source)
    "foldable",  #207 (line in Coconut source)
    "foldlRunner",  #208 (line in Coconut source)
    "foldrRunner",  #209 (line in Coconut source)
    "filter",  #210 (line in Coconut source)
    "intsInRange",  #211 (line in Coconut source)
    "tVarValue",  #212 (line in Coconut source)
    "hoist",  #213 (line in Coconut source)
    "byteStringBytes"]  #214 (line in Coconut source)
