#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15ac5db0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_free2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the free, comonad, recursion-schemes, logict, and async packages."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import traverse  #5 (line in Coconut source)
from prelude import toList  #5 (line in Coconut source)
from prelude.base.foldable import toList_  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.classes import lift  #10 (line in Coconut source)
import prelude.Control.Monad.Free as F  #11 (line in Coconut source)
import prelude.Control.Monad.Trans.Free as FT  #12 (line in Coconut source)
import prelude.Control.Monad.Trans.Iter as I  #13 (line in Coconut source)
import prelude.Data.Functor.Foldable as R  #14 (line in Coconut source)
from prelude.Control.Applicative.Free import Ap  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import liftAp  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import runAp  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import runAp_  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import hoistAp  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import retractAp  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import iterAp  #15 (line in Coconut source)
from prelude.Control.Applicative.Free import effects  #15 (line in Coconut source)
from prelude.Control.Comonad import extract  #25 (line in Coconut source)
from prelude.Control.Comonad import extend  #25 (line in Coconut source)
from prelude.Control.Comonad import liftW2  #25 (line in Coconut source)
from prelude.Control.Comonad import wfix  #25 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #25 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3d_U3e_U3e  #25 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3c_U40_U3e  #25 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U40_U3e  #25 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import coiter  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unwrap  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unfold as cofree_unfold  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import hoistCofree  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import leaves  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import shoots  #35 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unfoldM  #35 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #45 (line in Coconut source)
from prelude.Control.Comonad.Env import EnvT  #45 (line in Coconut source)
from prelude.Control.Comonad.Env import ask  #45 (line in Coconut source)
from prelude.Control.Comonad.Env import asks  #45 (line in Coconut source)
from prelude.Control.Comonad.Env import local  #45 (line in Coconut source)
from prelude.Control.Comonad.Store import store  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import StoreT  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import peeks  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import seek  #46 (line in Coconut source)
from prelude.Control.Comonad.Store import experiment  #46 (line in Coconut source)
from prelude.Control.Comonad.Traced import Traced  #55 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #55 (line in Coconut source)
from prelude.Control.Comonad.Traced import trace  #55 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import lower  #56 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import cohoist  #56 (line in Coconut source)
from prelude.Control.Monad.Logic import choose  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import observeT  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAllT  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import observeManyT  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import runLogicT  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import runLogic  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import hoistLogicT  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import ifte  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import once  #57 (line in Coconut source)
from prelude.Control.Monad.Logic import lnot  #57 (line in Coconut source)
from prelude.Control.Monad.State import get  #70 (line in Coconut source)
from prelude.Control.Monad.State import modify  #70 (line in Coconut source)
from prelude.Control.Monad.State import runState  #70 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #71 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #71 (line in Coconut source)
from prelude.Data.IORef import newIORef  #72 (line in Coconut source)
from prelude.Data.IORef import readIORef  #72 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #72 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #73 (line in Coconut source)
from prelude.Data.Tree import Node  #74 (line in Coconut source)


# Free applicatives:


def test_free_applicative() -> None:  #80 (line in Coconut source)
    m = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)(Ap.__pure__(lambda x: lambda y: (x, y)), liftAp([1, 2])), ((_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), liftAp([3,]))))  #81 (line in Coconut source)
    assert runAp_(lambda fx: [len(fx),], m) == [2, 1]  #82 (line in Coconut source)
    assert effects(m) == [[1, 2], [3,]]  #83 (line in Coconut source)
    assert retractAp(m) == [(1, 30), (2, 30)]  #84 (line in Coconut source)
    assert runAp(ident, hoistAp(lambda xs: xs[:1], m)) == [(1, 30),]  #85 (line in Coconut source)
    assert runAp(lambda xs: Just(xs[0]), m) == Just((1, 30))  #86 (line in Coconut source)
    assert iterAp(sum, (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), liftAp([1, 2, 3]))) == 12  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_applicative)  #80 (line in Coconut source)


def test_free_applicative_is_stack_safe() -> None:  #90 (line in Coconut source)
    m = traverse(lambda x: liftAp(x), list(range(3000)))  #91 (line in Coconut source)
    assert runAp(Just, m) == Just(list(range(3000)))  #92 (line in Coconut source)


# Free monads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_applicative_is_stack_safe)  #90 (line in Coconut source)


class Say(_coconut.NamedTuple("Say", [("msg", 'str'), ("rest", 'T.Any')])):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('msg', 'rest')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        msg: str  #98 (line in Coconut source)
        rest: T.Any  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg, rest,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Say:  #99 (line in Coconut source)
        return Say(self.msg, func(self.rest))  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg', 'rest'))  #99 (line in Coconut source)

class Ask(_coconut.NamedTuple("Ask", [("cont", 'T.Any')])):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('cont',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        cont: T.Any  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Ask:  #103 (line in Coconut source)
        return Ask(_coconut_base_compose(self.cont, (func, 0, False)))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cont',))  #103 (line in Coconut source)

if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def run_with(answer: str, instruction: T.Any) -> T.Any:  #106 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #106 (line in Coconut source)
            if _coconut.isinstance(instruction, Say) or _coconut.isinstance(instruction, Ask):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(instruction)  #106 (line in Coconut source)
        if _coconut.isinstance(instruction, Say):  #108 (line in Coconut source)
            msg = instruction.msg  #108 (line in Coconut source)
            rest = instruction.rest  #108 (line in Coconut source)
            return (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: [msg,]}, 2, ()))), rest)  #108 (line in Coconut source)
        if _coconut.isinstance(instruction, Ask):  #109 (line in Coconut source)
            cont = instruction.cont  #109 (line in Coconut source)
            return cont(answer)  #109 (line in Coconut source)


        raise _coconut.NotImplementedError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('2 answer, instruction', {"answer": 'str', "instruction": 'T.Any', "return": 'T.Any'})  #106 (line in Coconut source)
    def run_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Say):  #108 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Say and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Say, 'Say', 2)  #108 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #108 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #108 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(modify((_coconut_complex_partial(_coconut.operator.add, {1: [msg,]}, 2, ()))), rest)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("answer" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Ask):  #109 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Ask and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Ask, 'Ask', 1)  #109 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_3[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #109 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #109 (line in Coconut source)

                return _coconut_tail_call_of(cont)(answer)  #109 (line in Coconut source)



        if _coconut_match_check_0 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def run_with', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




@do  #112 (line in Coconut source)
@_coconut_lazy_annotated  #113 (line in Coconut source)
async def greeting() -> T.Any:  #113 (line in Coconut source)
    name = await FT.liftF(Ask(ident))  #114 (line in Coconut source)
    await lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: ["looking up " + name,]}, 2, ()))))  #115 (line in Coconut source)
    await FT.liftF(Say("hi " + name, ()))  #116 (line in Coconut source)
    return pure(len(name))  #117 (line in Coconut source)



def test_free_t() -> None:  #120 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, "Ann"), greeting()), []) == (  #121 (line in Coconut source)
        3, ["looking up Ann", "hi Ann"])  #122 (line in Coconut source)
    silent = FT.transFreeT(  #124 (line in Coconut source)
        lambda fx: Say("shh", fx.rest) if (_coconut.isinstance)(fx, Say) else fx, greeting())  #125 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, "Bo"), silent), []) == (  #127 (line in Coconut source)
        2, ["looking up Bo", "shh"])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t)  #120 (line in Coconut source)


def test_free_t_steps() -> None:  #132 (line in Coconut source)
    say = (lambda msg: FT.liftF(Say(msg, ())))  #133 (line in Coconut source)
    program = (seqM)((seqM)((seqM)(say("a"), say("b")), say("c")), pure(1))  #134 (line in Coconut source)
    run = (lambda m: runState(FT.iterT(_coconut_partial(run_with, ""), m), []))  #135 (line in Coconut source)
    assert run(program) == (1, ["a", "b", "c"])  #136 (line in Coconut source)
    assert run(FT.cutoff(4, program)) == (Just(1), ["a", "b", "c"])  #137 (line in Coconut source)
    assert run(FT.cutoff(2, program)) == (nothing, ["a", "b"])  #138 (line in Coconut source)
    assert run(FT.intersperseT(Say("-", ()), program)) == (1, ["a", "-", "b", "-", "c"])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_steps)  #132 (line in Coconut source)


def test_join_free_t() -> None:  #142 (line in Coconut source)
    program = (bind)(FT.liftF([1, 2]),  #143 (line in Coconut source)
        (lambda x: (seqM)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))), FT.liftF([x, x * 10]))))  #144 (line in Coconut source)
    joined, effects_run = runState(FT.joinFreeT(program), [])  #146 (line in Coconut source)
    assert effects_run == [1, 2]  #147 (line in Coconut source)
    assert F.retract(joined) == [1, 10, 2, 20]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_join_free_t)  #142 (line in Coconut source)


def test_free_t_retract() -> None:  #151 (line in Coconut source)
    program = (bind)(FT.liftF([1, 2]), (lambda x: FT.liftF([x, x * 10])))  #152 (line in Coconut source)
    assert F.retract((bind)(F.liftF([1, 2]), (lambda x: F.liftF([x, x * 10])))) == [  #153 (line in Coconut source)
        1, 10, 2, 20]  #154 (line in Coconut source)
    assert (  #156 (line in Coconut source)
        unIO(  #157 (line in Coconut source)
            FT.iterT(  #158 (line in Coconut source)
                lambda io: (bind)(io, ident),  #159 (line in Coconut source)
                (bind)(FT.liftF(IO(lambda: 3)), (lambda x: FT.liftF(IO(lambda: x + 1))))))  #160 (line in Coconut source)
        == 4)  #163 (line in Coconut source)
    assert (isinstance)(program, FT.FreeT)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_retract)  #151 (line in Coconut source)


def test_free_t_is_stack_safe() -> None:  #168 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def count_down(n: int) -> T.Any:  #169 (line in Coconut source)
        return _coconut_tail_call_of((bind))(FT.liftF(Identity(n)), (lambda k: count_down(k - 1) if k > 0 else pure("done")))  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, lambda: {"int": lambda: int, "T": lambda: T})  #169 (line in Coconut source)


    assert (  #172 (line in Coconut source)
        unIO(FT.iterT(lambda fx: (bind)(IO(lambda: ()), (lambda _: fx.runIdentity)), count_down(3000)))  #173 (line in Coconut source)
        == "done")  #174 (line in Coconut source)
    left = reduce(  #176 (line in Coconut source)
        lambda m, _: (bind)(m, (lambda x: FT.FreeT.__pure__(x + 1))),  #177 (line in Coconut source)
        range(3000),  #178 (line in Coconut source)
        FT.liftF(Identity(0)))  #179 (line in Coconut source)
    assert unIO(FT.iterT(((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), left)) == 3000  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_is_stack_safe)  #168 (line in Coconut source)


def test_free_functions() -> None:  #184 (line in Coconut source)
    program = (bind)(F.liftF(Say("a", ())), (lambda _: F.liftF(Say("b", 5))))  #185 (line in Coconut source)
    assert F.iter(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), F.cutoff(3, program)) == Just(5)  #186 (line in Coconut source)
    assert F.iter(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), F.cutoff(1, program)) == nothing  #187 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, ""), F.toFreeT(program)), []) == (5, ["a", "b"])  #188 (line in Coconut source)
    counted = F.unfoldM(lambda n: IO(lambda: Right([n - 1, n - 2]) if n > 1 else Left(n)), 5)  #189 (line in Coconut source)
    assert F.iter(sum, unIO(counted)) == 5  #190 (line in Coconut source)


# IterT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_functions)  #184 (line in Coconut source)


@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def collatz(n: int) -> T.Any:  #197 (line in Coconut source)
    await I.step  #198 (line in Coconut source)
    return pure(n) if n == 1 else collatz(3 * n + 1 if n % 2 else n // 2)  #199 (line in Coconut source)



def test_iter() -> None:  #202 (line in Coconut source)
    assert runIdentity(I.retract(collatz(6))) == 1  #203 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(10, collatz(6)))) == Just(1)  #204 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(8, collatz(6)))) == nothing  #205 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(500, I.never))) == nothing  #206 (line in Coconut source)
    assert (  #207 (line in Coconut source)
        runIdentity(  #208 (line in Coconut source)
            I.retract(I.interleave([collatz(6), collatz(1), I.delay(lambda: pure("x"))])))  #209 (line in Coconut source)
        == [1, 1, "x"])  #211 (line in Coconut source)
    assert runIdentity(I.retract(I.race([I.never, collatz(6)]))) == 1  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_iter)  #202 (line in Coconut source)


def test_until_just() -> None:  #216 (line in Coconut source)
    ref = unIO(newIORef(0))  #217 (line in Coconut source)
    poll = (  #218 (line in Coconut source)
        (bind)(  #221 (line in Coconut source)
        (seqM)(  #220 (line in Coconut source)
        modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))),  #219 (line in Coconut source)
        readIORef(ref)),  #220 (line in Coconut source)
        (lambda n: pure(Just(n) if n == 3 else nothing))))  #221 (line in Coconut source)
    assert unIO(I.retract(I.untilJust(poll))) == 3  #223 (line in Coconut source)


# Cofree:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_until_just)  #216 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _values(w: T.Any) -> T.List[T.Any]:  #229 (line in Coconut source)
    return _coconut_tail_call_of(toList_)(w)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #229 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def nats() -> Cofree[int]:  #232 (line in Coconut source)
    return _coconut_tail_call_of(coiter)(lambda n: Identity(n + 1), 0)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nats)  #232 (line in Coconut source)


def stream_take(n: int, w: Cofree[T.Any]) -> T.List[T.Any]:  #235 (line in Coconut source)
    return ([_coconut_obj.head for _coconut_obj in  #237 (line in Coconut source)
        _coconut_iter_getitem(iterate((_coconut_forward_compose(unwrap, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))))), w), _coconut.slice(None, n))])  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream_take)  #235 (line in Coconut source)


def test_cofree_streams() -> None:  #242 (line in Coconut source)
    assert stream_take(4, nats()) == [0, 1, 2, 3]  #243 (line in Coconut source)
    assert stream_take(4, fmap((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), nats())) == [0, 1, 4, 9]  #244 (line in Coconut source)
    assert stream_take(3, (_coconut_op_U3d_U3e_U3e)(nats(), (lambda w: sum(stream_take(3, w))))) == [3, 6, 9]  #245 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, Identity((b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #248 (line in Coconut source)
    else:  #246 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #246 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #246 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #246 (line in Coconut source)
                a = _coconut.unmatched  #248 (line in Coconut source)
                b = _coconut.unmatched  #248 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #246 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_4[0]  #246 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_4[1]  #246 (line in Coconut source)
            if _coconut_match_kwargs:  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
            a = _coconut_match_set_name_a  #246 (line in Coconut source)
            b = _coconut_match_set_name_b  #246 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #246 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
            return (a, Identity((b, a + b)))  #248 (line in Coconut source)

    assert (  #246 (line in Coconut source)
        stream_take(  #247 (line in Coconut source)
            3, cofree_unfold((((lambda _coconut_lambda_arg_0: ([((a, Identity((b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (0, 1)))  #248 (line in Coconut source)
        == [0, 1, 1])  #250 (line in Coconut source)
    assert repr(nats()) == "Cofree(0, ...)"  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree_streams)  #242 (line in Coconut source)


def test_cofree_trees() -> None:  #255 (line in Coconut source)
    tree = coiter(lambda n: [n - 1, n - 2] if n > 1 else [], 3)  #256 (line in Coconut source)
    assert toList_(T.cast(T.Any, tree)) == [3, 2, 1, 0, 1]  #257 (line in Coconut source)
    assert tree == coiter(lambda n: [n - 1, n - 2] if n > 1 else [], 3)  #258 (line in Coconut source)
    assert (fmap)(toList_, traverse(lambda x: Just(x + 1), tree)) == Just([4, 3, 2, 1, 2])  #259 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x else nothing, tree) == nothing  #260 (line in Coconut source)
    assert (_values)(leaves(lambda x: Identity(-x), tree).runIdentity) == [3, 2, -1, 0, -1]  #261 (line in Coconut source)
    assert (_values)(shoots(lambda x: Identity(-x), tree).runIdentity) == [-3, -2, 1, 0, 1]  #262 (line in Coconut source)
    assert (_values)(hoistCofree(lambda xs: xs[:1], tree)) == [3, 2, 1]  #263 (line in Coconut source)
    assert (fmap)(toList_, unfoldM(lambda n: Just((n, [n - 1,] if n else [])), 2)) == Just(  #264 (line in Coconut source)
        [2, 1, 0])  #265 (line in Coconut source)
    _coconut_match_to_0 = tree  #267 (line in Coconut source)
    _coconut_match_check_1 = False  #267 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #267 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #267 (line in Coconut source)
        x = _coconut.unmatched  #267 (line in Coconut source)
        y = _coconut.unmatched  #267 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Cofree if TYPE_CHECKING or _coconut_type(Cofree) is _coconut_type else _coconut_checkable(Cofree)):  #267 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_to_0, Cofree, 'Cofree', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #267 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #267 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_5[1]  #267 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #267 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Cofree if TYPE_CHECKING or _coconut_type(Cofree) is _coconut_type else _coconut_checkable(Cofree)):  #267 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Cofree, 'Cofree', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[0]  #267 (line in Coconut source)
                        _coconut_match_check_1 = True  #267 (line in Coconut source)
    if _coconut_match_check_1:  #267 (line in Coconut source)
        x = _coconut_match_set_name_x  #267 (line in Coconut source)
        y = _coconut_match_set_name_y  #267 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #267 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Cofree(x, [Cofree(y, _), _]) in tree:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
    if _coconut_match_check_1:  #267 (line in Coconut source)
        assert (x, y) == (3, 2)  #268 (line in Coconut source)
    else:  #269 (line in Coconut source)
        assert False  #270 (line in Coconut source)


# Comonads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree_trees)  #255 (line in Coconut source)


def test_comonad_apply() -> None:  #276 (line in Coconut source)
    assert liftW2((_coconut.operator.add), Env("a", 1), Env("b", 2)) == Env("ab", 3)  #277 (line in Coconut source)
    assert (_coconut_op_U3c_U40_U3e)(Env("a", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Env("b", 2)) == Env("ab", 3)  #278 (line in Coconut source)
    assert (_coconut_op_U40_U3e)(Env("a", 0), Env("b", 2)) == Env("ab", 2)  #279 (line in Coconut source)
    pair = liftW2(lambda x, y: (x, y), store((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), "a"), store((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), "b"))  #280 (line in Coconut source)
    assert (pos(pair), extract(pair)) == ("ab", ("ab!", "abab"))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_apply)  #276 (line in Coconut source)


def test_wfix_is_a_spreadsheet() -> None:  #284 (line in Coconut source)
    sheet = {  #285 (line in Coconut source)
        "price": lambda _: 20,  #286 (line in Coconut source)
        "count": lambda _: 3,  #287 (line in Coconut source)
        "total": lambda w: peek("price", w) * peek("count", w),  #288 (line in Coconut source)
        "taxed": lambda w: peek("total", w) * 1.1}  #289 (line in Coconut source)
    assert wfix(store(sheet.__getitem__, "total")) == 60  #291 (line in Coconut source)
    assert round(wfix(store(sheet.__getitem__, "taxed"))) == 66  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wfix_is_a_spreadsheet)  #284 (line in Coconut source)


def test_cokleisli() -> None:  #295 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_lambda_1 = (lambda ne: (sum(toList(ne))))  #296 (line in Coconut source)
    else:  #296 (line in Coconut source)
        def _coconut_lambda_1(ne):  #296 (line in Coconut source)
            return sum(toList(ne))  #296 (line in Coconut source)

    total = Cokleisli(((lambda ne: (sum(toList(ne)))) if TYPE_CHECKING else _coconut_lambda_1))  #296 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_lambda_2 = (lambda ne: (max(toList(ne))))  #297 (line in Coconut source)
    else:  #297 (line in Coconut source)
        def _coconut_lambda_2(ne):  #297 (line in Coconut source)
            return max(toList(ne))  #297 (line in Coconut source)

    biggest = Cokleisli(((lambda ne: (max(toList(ne)))) if TYPE_CHECKING else _coconut_lambda_2))  #297 (line in Coconut source)
    assert total.runCokleisli(NonEmpty(1, [2, 3])) == 6  #298 (line in Coconut source)
    assert total.__andThen__(biggest).runCokleisli(NonEmpty(1, [2, 3])) == 6  #299 (line in Coconut source)
    assert (  #300 (line in Coconut source)
        ((bind)((_coconut_op_U3c_U24_U3e)((lambda x: lambda y: (x, y)), total), (lambda f: fmap(f, biggest)))).runCokleisli(  #301 (line in Coconut source)
            NonEmpty(1, [2, 3]))  #302 (line in Coconut source)
        == (6, 3))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cokleisli)  #295 (line in Coconut source)


def test_comonad_transformers() -> None:  #308 (line in Coconut source)
    w = EnvT("env", NonEmpty(1, [2, 3]))  #309 (line in Coconut source)
    assert extract(w) == 1  #310 (line in Coconut source)
    assert ask(w) == "env"  #311 (line in Coconut source)
    assert asks(len, local((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), w)) == 4  #312 (line in Coconut source)
    assert lower(extend(lambda v: (ask(v), sum(toList(lower(v)))), w)) == NonEmpty(  #313 (line in Coconut source)
        ("env", 6), [("env", 5), ("env", 3)])  #314 (line in Coconut source)
    assert cohoist(_coconut_base_compose(extract, (Identity, 0, False)), w) == EnvT("env", Identity(1))  #316 (line in Coconut source)
    s = StoreT(NonEmpty((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())),]), 5)  #317 (line in Coconut source)
    assert (extract(s), pos(s), peek(1, s), peeks((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())), s)) == (6, 5, 2, 5)  #318 (line in Coconut source)
    assert lower(s) == NonEmpty(6, [10,])  #319 (line in Coconut source)
    assert lower(extend(lambda v: extract(v) + pos(v), s)) == NonEmpty(11, [15,])  #320 (line in Coconut source)
    assert extract(seek(0, s)) == 1  #321 (line in Coconut source)
    assert experiment((lambda x: [x, x + 1]), T.cast(T.Any, s)) == [6, 7]  #322 (line in Coconut source)
    t = TracedT(Identity(ident))  #323 (line in Coconut source)
    assert trace("ab", t) == "ab"  #324 (line in Coconut source)
    assert trace("b", extend(_coconut_partial(trace, "a"), t)) == "ba"  #325 (line in Coconut source)
    if TYPE_CHECKING:  #326 (line in Coconut source)
        _coconut_lambda_3 = (lambda m: ((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))))  #326 (line in Coconut source)
    else:  #326 (line in Coconut source)
        def _coconut_lambda_3(m):  #326 (line in Coconut source)
            return (_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))  #326 (line in Coconut source)

    assert (trace)("x", (_coconut_op_U3c_U40_U3e)(Traced(((lambda m: ((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ())))) if TYPE_CHECKING else _coconut_lambda_3)), Traced(ident))) == "xx"  #326 (line in Coconut source)


# Recursion schemes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_transformers)  #308 (line in Coconut source)


def test_zygo_and_friends() -> None:  #332 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #333 (line in Coconut source)
    def is_even(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #333 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        if not _coconut_match_check_2:  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #334 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_9, R.Nil):  #334 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, R.Nil, 'R.Nil', 0)  # type: _coconut_matched_fields  #334 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_2 = True  #334 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #334 (line in Coconut source)
                        _coconut_match_check_2 = None  #334 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, R.Nil, 'R.Nil', 0, ())  #334 (line in Coconut source)
            if _coconut_match_check_2:  #334 (line in Coconut source)

                return True  #334 (line in Coconut source)

        if not _coconut_match_check_2:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #335 (line in Coconut source)
                _coconut_match_set_name_even = _coconut.unmatched  #335 (line in Coconut source)
                even = _coconut.unmatched  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, R.Cons):  #335 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_even = _coconut_match_temp_12[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_2 = True  #335 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #335 (line in Coconut source)
                        _coconut_match_check_2 = None  #335 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, R.Cons, 'R.Cons', 2, ())  #335 (line in Coconut source)
            if _coconut_match_check_2:  #335 (line in Coconut source)
                even = _coconut_match_set_name_even  #335 (line in Coconut source)

                return not even  #335 (line in Coconut source)


        if not _coconut_match_check_2:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def is_even', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #333 (line in Coconut source)



    @_coconut_match_params('1 _coconut_match_arg_0')  #337 (line in Coconut source)
    def alternating(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #337 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        if not _coconut_match_check_3:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, R.Nil):  #338 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, R.Nil, 'R.Nil', 0)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_3 = True  #338 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #338 (line in Coconut source)
                        _coconut_match_check_3 = None  #338 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, R.Nil, 'R.Nil', 0, ())  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)

                return 0  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_even = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_total = _coconut.unmatched  #339 (line in Coconut source)
                x = _coconut.unmatched  #339 (line in Coconut source)
                even = _coconut.unmatched  #339 (line in Coconut source)
                total = _coconut.unmatched  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_15, R.Cons):  #339 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #339 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[1]  #339 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #339 (line in Coconut source)
                            _coconut_match_set_name_even = _coconut_match_temp_17[0]  #339 (line in Coconut source)
                            _coconut_match_set_name_total = _coconut_match_temp_17[1]  #339 (line in Coconut source)
                            if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                _coconut_match_check_3 = True  #339 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #339 (line in Coconut source)
                        _coconut_match_check_3 = None  #339 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, R.Cons, 'R.Cons', 2, ())  #339 (line in Coconut source)
            if _coconut_match_check_3:  #339 (line in Coconut source)
                x = _coconut_match_set_name_x  #339 (line in Coconut source)
                even = _coconut_match_set_name_even  #339 (line in Coconut source)
                total = _coconut_match_set_name_total  #339 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #339 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(R.Cons(x, (even, total)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)

                return x - total if even else x + total  #339 (line in Coconut source)


        if not _coconut_match_check_3:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alternating', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #337 (line in Coconut source)



    assert R.zygo(is_even, alternating, [1, 2, 3]) == -4  #341 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #343 (line in Coconut source)
    def sum_alg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #343 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        if not _coconut_match_check_4:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #344 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_18, R.Nil):  #344 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, R.Nil, 'R.Nil', 0)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_4 = True  #344 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #344 (line in Coconut source)
                        _coconut_match_check_4 = None  #344 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, R.Nil, 'R.Nil', 0, ())  #344 (line in Coconut source)
            if _coconut_match_check_4:  #344 (line in Coconut source)

                return 0  #344 (line in Coconut source)

        if not _coconut_match_check_4:  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #345 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #345 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #345 (line in Coconut source)
                x = _coconut.unmatched  #345 (line in Coconut source)
                acc = _coconut.unmatched  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_20, R.Cons):  #345 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #345 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_temp_21[1]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_4 = True  #345 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #345 (line in Coconut source)
                        _coconut_match_check_4 = None  #345 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, R.Cons, 'R.Cons', 2, ())  #345 (line in Coconut source)
            if _coconut_match_check_4:  #345 (line in Coconut source)
                x = _coconut_match_set_name_x  #345 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #345 (line in Coconut source)

                return x + acc  #345 (line in Coconut source)


        if not _coconut_match_check_4:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sum_alg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #343 (line in Coconut source)



    assert (  #347 (line in Coconut source)
        R.prepro((  #348 (line in Coconut source)
                lambda layer: R.Cons(  #350 (line in Coconut source)
                    layer.head * 2, layer.tail  #351 (line in Coconut source)
                ) if (isinstance)(layer, R.Cons) else layer),  #352 (line in Coconut source)
            sum_alg,  #354 (line in Coconut source)
            [1, 1, 1])  #355 (line in Coconut source)
        == 7)  #357 (line in Coconut source)
    assert R.gcata(R.distCata, (lambda layer: sum_alg(fmap(extract, layer))), [1, 2, 3]) == 6  #359 (line in Coconut source)
    assert (  #360 (line in Coconut source)
        R.gcata(  #361 (line in Coconut source)
            _coconut_partial(R.distZygo, is_even),  #362 (line in Coconut source)
            (lambda layer: alternating(fmap((lambda w: (ask(w), extract(w))), layer))),  #363 (line in Coconut source)
            [1, 2, 3])  #364 (line in Coconut source)
        == -4)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zygo_and_friends)  #332 (line in Coconut source)


def fib_alg(layer: T.Any) -> int:  #370 (line in Coconut source)
    _coconut_case_match_to_0 = layer  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_sentinel  #372 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #372 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #372 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #372 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #372 (line in Coconut source)
            a = _coconut.unmatched  #372 (line in Coconut source)
            b = _coconut.unmatched  #372 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #372 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #372 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_temp_22[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Cofree if TYPE_CHECKING or _coconut_type(Cofree) is _coconut_type else _coconut_checkable(Cofree)):  #372 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Cofree, 'Cofree', 2)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_24[0]  #372 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[1]  #372 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #372 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #372 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_temp_26[0]  #372 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_27, Cofree if TYPE_CHECKING or _coconut_type(Cofree) is _coconut_type else _coconut_checkable(Cofree)):  #372 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Cofree, 'Cofree', 2)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                                    if _coconut_match_temp_28 is not None:  #372 (line in Coconut source)
                                        _coconut_match_set_name_b = _coconut_match_temp_28[0]  #372 (line in Coconut source)
                                        _coconut_case_match_check_0 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_0:  #372 (line in Coconut source)
            a = _coconut_match_set_name_a  #372 (line in Coconut source)
            b = _coconut_match_set_name_b  #372 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #372 (line in Coconut source)
        return a + b  #373 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #374 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #374 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #374 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #374 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #374 (line in Coconut source)
            return 1  #375 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #376 (line in Coconut source)
        return 0  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fib_alg)  #370 (line in Coconut source)


def test_histo_futu_chrono() -> None:  #380 (line in Coconut source)
    assert R.histo(fib_alg, 30) == 832040  #381 (line in Coconut source)
    assert R.gcata(R.distHisto, fib_alg, 12) == 144  #382 (line in Coconut source)
    doubled = (lambda n: R.Nil() if n == 0 else R.Cons(n, F.Free(R.Cons(n, F.Pure(n - 1)))))  #383 (line in Coconut source)
    assert R.futu(doubled, 3) == [3, 3, 2, 2, 1, 1]  #384 (line in Coconut source)
    assert R.chrono(fib_alg, (lambda n: Just(F.Pure(n - 1)) if n else nothing), 20) == 6765  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histo_futu_chrono)  #380 (line in Coconut source)


def test_elgot() -> None:  #388 (line in Coconut source)
    # the product of a list, stopping at a 0
    assert R.elgot(  #390 (line in Coconut source)
        (lambda layer: layer.head * layer.tail), (  #391 (line in Coconut source)
            lambda xs: Left(1) if not xs else Left(0) if xs[0] == 0 else Right(  #393 (line in Coconut source)
                R.Cons(xs[0], xs[1:]))),  #394 (line in Coconut source)
        [2, 0, None]  #397 (line in Coconut source)
        ) == 0  #398 (line in Coconut source)
    if TYPE_CHECKING:  #399 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([([seed,] + (  #401 (line in Coconut source)
                    layer.tail if (isinstance)(layer, R.Cons) else [])) for  #402 (line in Coconut source)
                [seed, layer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #401 (line in Coconut source)
    else:  #399 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #399 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut.unmatched  #399 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut.unmatched  #399 (line in Coconut source)
                seed = _coconut.unmatched  #401 (line in Coconut source)
                layer = _coconut.unmatched  #401 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seed, layer))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[0]  #399 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 2)):  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seed, layer))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_match_temp_30[0]  #399 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_match_temp_30[1]  #399 (line in Coconut source)
            if _coconut_match_kwargs:  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seed, layer))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #399 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #399 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #399 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((seed, layer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)
            return [seed,] + (  #401 (line in Coconut source)
                        layer.tail if (isinstance)(layer, R.Cons) else [])  #402 (line in Coconut source)

    assert R.coelgot((  #399 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([([seed,] + (  #401 (line in Coconut source)
                layer.tail if (isinstance)(layer, R.Cons) else [])) for  #402 (line in Coconut source)
            [seed, layer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #401 (line in Coconut source)
        (lambda n: R.Cons(n, n - 1) if n else R.Nil()),  #405 (line in Coconut source)
        3  #406 (line in Coconut source)
        ) == [3, 2, 1, 0]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elgot)  #388 (line in Coconut source)


def test_mendler_and_transverse() -> None:  #410 (line in Coconut source)
    def size(rec: T.Any, layer: T.Any) -> int:  #411 (line in Coconut source)
        return 1 + sum((rec(t) for t in layer.subForest))  #411 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(size, None, lambda: {"T": lambda: T, "int": lambda: int})  #411 (line in Coconut source)


    assert R.mcata(size, Node(1, [Node(2, []), Node(3, [])])) == 3  #412 (line in Coconut source)

    @_coconut_tco  #414 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #414 (line in Coconut source)
    def evens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #414 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #414 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

        if TYPE_CHECKING:  #414 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #414 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
        if not _coconut_match_check_5:  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #415 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #415 (line in Coconut source)
                x = _coconut.unmatched  #415 (line in Coconut source)
                xs = _coconut.unmatched  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #415 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_31, R.Cons):  #415 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, R.Cons, 'R.Cons', 2)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #415 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_32[1]  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_5 = True  #415 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #415 (line in Coconut source)
                        _coconut_match_check_5 = None  #415 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_31, R.Cons, 'R.Cons', 2, ())  #415 (line in Coconut source)
            if _coconut_match_check_5:  #415 (line in Coconut source)
                x = _coconut_match_set_name_x  #415 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #415 (line in Coconut source)
                if x % 2 == 0:  #415 (line in Coconut source)

                    return (fmap)(_coconut_partial(R.Cons, x), xs)  #415 (line in Coconut source)
                else:  #415 (line in Coconut source)
                    _coconut_match_check_5 = False  #415 (line in Coconut source)

        if not _coconut_match_check_5:  #416 (line in Coconut source)
            if TYPE_CHECKING:  #416 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #416 (line in Coconut source)
            if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #416 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_33, R.Nil):  #416 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, R.Nil, 'R.Nil', 0)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_5 = True  #416 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #416 (line in Coconut source)
                        _coconut_match_check_5 = None  #416 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_33, R.Nil, 'R.Nil', 0, ())  #416 (line in Coconut source)
            if _coconut_match_check_5:  #416 (line in Coconut source)

                return _coconut_tail_call_of(Just)(R.Nil())  #416 (line in Coconut source)

        if not _coconut_match_check_5:  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #417 (line in Coconut source)
            if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_5 = True  #417 (line in Coconut source)
            if _coconut_match_check_5:  #417 (line in Coconut source)

                return nothing  #417 (line in Coconut source)


        if not _coconut_match_check_5:  #414 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evens', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #414 (line in Coconut source)



    assert R.transverse(evens, [2, 4]) == Just([2, 4])  #419 (line in Coconut source)
    assert R.transverse(evens, [2, 3]) == nothing  #420 (line in Coconut source)


# LogicT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mendler_and_transverse)  #410 (line in Coconut source)


def test_logic_t() -> None:  #426 (line in Coconut source)
    noisy = (bind)(choose([1, 2, 3]),  #427 (line in Coconut source)
        (lambda x: (bind)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))), (lambda _: pure(x * 10)))))  #428 (line in Coconut source)
    assert runState(observeAllT(noisy), []) == ([10, 20, 30], [1, 2, 3])  #430 (line in Coconut source)
    assert runState(observeManyT(2, noisy), []) == ([10, 20], [1, 2])  #431 (line in Coconut source)
    assert unIO(observeT((bind)(lift(IO(lambda: 5)), _coconut_forward_compose((lambda n: range(n, n + 2)), choose)))) == 5  #432 (line in Coconut source)
    assert (  #433 (line in Coconut source)
        runState(runLogicT(noisy, lambda x, rest: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), rest), pure(0)), [])[0] == 60)  #434 (line in Coconut source)
    assert runLogic(choose([1, 2]), lambda x, acc: [x,] + acc, []) == [1, 2]  #436 (line in Coconut source)
    assert unIO(observeAllT(hoistLogicT(lambda m: IO(lambda: runState(m, [])[0]), noisy))) == [  #437 (line in Coconut source)
        10, 20, 30]  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t)  #426 (line in Coconut source)


def test_logic_t_controls() -> None:  #442 (line in Coconut source)
    flip_ = (bind)((seqM)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), lift(get)), (lambda n: pure(n)))  #443 (line in Coconut source)
    assert runState(observeAllT(once((_coconut_op_U3c_U7c_U3e)(flip_, flip_))), 0) == ([1,], 1)  #444 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        runState(observeAllT(ifte(flip_, lambda n: pure(("then", n)), pure("else"))), 0)  #446 (line in Coconut source)
        == ([("then", 1),], 1))  #447 (line in Coconut source)
    assert runState(observeAllT(lnot(flip_)), 0) == ([], 1)  #449 (line in Coconut source)
    assert observeAll(ifte(choose([]), pure, pure("else"))) == ["else",]  #450 (line in Coconut source)
    try:  #451 (line in Coconut source)
        observeAll(flip_)  #452 (line in Coconut source)
    except TypeError:  #453 (line in Coconut source)
        pass  #454 (line in Coconut source)
    else:  #455 (line in Coconut source)
        assert False  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t_controls)  #442 (line in Coconut source)


def test_logic_t_is_stack_safe() -> None:  #459 (line in Coconut source)
    m = (bind)(choose(range(3000)), (lambda x: lift(IO(lambda: x))))  #460 (line in Coconut source)
    assert unIO(observeAllT(m)) == list(range(3000))  #461 (line in Coconut source)
    assert unIO(observeAllT(choose(range(3000)))) == list(range(3000))  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t_is_stack_safe)  #459 (line in Coconut source)
