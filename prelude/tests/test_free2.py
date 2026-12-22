#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd7c2dca

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/tests/test_free2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the free, comonad, recursion-schemes, logict, and async packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Control.Comonad import extract  #16 (line in Coconut source)
from prelude.Control.Comonad import extend  #16 (line in Coconut source)
from prelude.Control.Comonad import liftW2  #16 (line in Coconut source)
from prelude.Control.Comonad import wfix  #16 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #16 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3d_U3e_U3e  #16 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U3c_U40_U3e  #16 (line in Coconut source)
from prelude.Control.Comonad import _coconut_op_U40_U3e  #16 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import coiter  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unwrap  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unfold as cofree_unfold  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import hoistCofree  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import leaves  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import shoots  #26 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unfoldM  #26 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #36 (line in Coconut source)
from prelude.Control.Comonad.Env import EnvT  #36 (line in Coconut source)
from prelude.Control.Comonad.Env import ask  #36 (line in Coconut source)
from prelude.Control.Comonad.Env import asks  #36 (line in Coconut source)
from prelude.Control.Comonad.Env import local  #36 (line in Coconut source)
from prelude.Control.Comonad.Store import store  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import StoreT  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import peeks  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import seek  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import experiment  #37 (line in Coconut source)
from prelude.Control.Comonad.Traced import Traced  #38 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #38 (line in Coconut source)
from prelude.Control.Comonad.Traced import trace  #38 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import lower  #39 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import cohoist  #39 (line in Coconut source)
from prelude.Control.Monad.Logic import choose  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import observeT  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAllT  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import observeManyT  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import runLogicT  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import runLogic  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import hoistLogicT  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import ifte  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import once  #40 (line in Coconut source)
from prelude.Control.Monad.Logic import lnot  #40 (line in Coconut source)
from prelude.Control.Monad.State import get  #53 (line in Coconut source)
from prelude.Control.Monad.State import modify  #53 (line in Coconut source)
from prelude.Control.Monad.State import runState  #53 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #54 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #54 (line in Coconut source)
from prelude.Data.IORef import newIORef  #55 (line in Coconut source)
from prelude.Data.IORef import readIORef  #55 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #55 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #56 (line in Coconut source)
from prelude.Data.Tree import Node  #57 (line in Coconut source)


# Free applicatives:


def test_free_applicative() -> None:  #63 (line in Coconut source)
    m = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)(Ap.__pure__(lambda x: lambda y: (x, y)), liftAp([1, 2])), ((_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), liftAp([3,]))))  #64 (line in Coconut source)
    assert runAp_(lambda fx: [len(fx),], m) == [2, 1]  #65 (line in Coconut source)
    assert effects(m) == [[1, 2], [3,]]  #66 (line in Coconut source)
    assert retractAp(m) == [(1, 30), (2, 30)]  #67 (line in Coconut source)
    assert runAp(ident, hoistAp(lambda xs: xs[:1], m)) == [(1, 30),]  #68 (line in Coconut source)
    assert runAp(lambda xs: Just(xs[0]), m) == Just((1, 30))  #69 (line in Coconut source)
    assert iterAp(sum, (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), liftAp([1, 2, 3]))) == 12  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_applicative)  #63 (line in Coconut source)


def test_free_applicative_is_stack_safe() -> None:  #73 (line in Coconut source)
    m = traverse(lambda x: liftAp(x), list(range(3000)))  #74 (line in Coconut source)
    assert runAp(Just, m) == Just(list(range(3000)))  #75 (line in Coconut source)


# Free monads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_applicative_is_stack_safe)  #73 (line in Coconut source)


class Say(_coconut.typing.NamedTuple("Say", [("msg", 'str'), ("rest", 'T.Any')])):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('msg', 'rest')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        msg: str  #81 (line in Coconut source)
        rest: T.Any  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg, rest,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Say:  #82 (line in Coconut source)
        return Say(self.msg, func(self.rest))  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg', 'rest'))  #82 (line in Coconut source)

class Ask(_coconut.typing.NamedTuple("Ask", [("cont", 'T.Any')])):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('cont',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        cont: T.Any  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Ask:  #86 (line in Coconut source)
        return Ask(_coconut_base_compose(self.cont, (func, 0, False)))  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cont',))  #86 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def run_with(answer: str, instruction: T.Any) -> T.Any:  #89 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(answer: str, instruction: T.Any) -> None:  #89 (line in Coconut source)
        if _coconut.isinstance(instruction, Say) or _coconut.isinstance(instruction, Ask):  #89 (line in Coconut source)
            pass  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            _coconut.match_must_be_total(instruction)  #89 (line in Coconut source)

else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 answer, instruction', {"answer": 'str', "instruction": 'T.Any', "return": 'T.Any'})  #90 (line in Coconut source)
    def run_with(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #89 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #89 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #89 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Say)):  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #91 (line in Coconut source)
                if TYPE_CHECKING:  #91 (line in Coconut source)
                    msg = _coconut_sentinel  #91 (line in Coconut source)
                    rest = _coconut_sentinel  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Say):  #91 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Say, 'Say', 2)  #91 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_1[0]  #91 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #91 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #91 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #91 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #91 (line in Coconut source)

            if _coconut_match_check_0:  #91 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(modify((_coconut_complex_partial(_coconut.operator.add, {1: [msg,]}, 2, ()))), rest)  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Ask)):  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                    answer = _coconut_sentinel  #92 (line in Coconut source)
                    cont = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("answer" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                    _coconut_match_set_name_answer = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Ask):  #92 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Ask, 'Ask', 1)  #92 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_3[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    if _coconut_match_set_name_answer is not _coconut_sentinel:  #92 (line in Coconut source)
                        answer = _coconut_match_set_name_answer  #92 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #92 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #92 (line in Coconut source)

            if _coconut_match_check_0:  #92 (line in Coconut source)

                    return _coconut_tail_call_of(cont)(answer)  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def run_with:', _coconut_match_args)  #89 (line in Coconut source)




@do  #95 (line in Coconut source)
async def greeting() -> T.Any:  #96 (line in Coconut source)
    name = await FT.liftF(Ask(ident))  #97 (line in Coconut source)
    await lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: ["looking up " + name,]}, 2, ()))))  #98 (line in Coconut source)
    await FT.liftF(Say("hi " + name, ()))  #99 (line in Coconut source)
    return pure(len(name))  #100 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(greeting)  #95 (line in Coconut source)


def test_free_t() -> None:  #103 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, "Ann"), greeting()), []) == (3, ["looking up Ann", "hi Ann"])  #104 (line in Coconut source)
    silent = FT.transFreeT(lambda fx: Say("shh", fx.rest) if (isinstance)(fx, Say) else fx, greeting())  #105 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, "Bo"), silent), []) == (2, ["looking up Bo", "shh"])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t)  #103 (line in Coconut source)


def test_free_t_steps() -> None:  #109 (line in Coconut source)
    say = (lambda msg: FT.liftF(Say(msg, ())))  #110 (line in Coconut source)
    program = (seqM)((seqM)((seqM)(say("a"), say("b")), say("c")), pure(1))  #111 (line in Coconut source)
    run = (lambda m: runState(FT.iterT(_coconut_partial(run_with, ""), m), []))  #112 (line in Coconut source)
    assert run(program) == (1, ["a", "b", "c"])  #113 (line in Coconut source)
    assert run(FT.cutoff(4, program)) == (Just(1), ["a", "b", "c"])  #114 (line in Coconut source)
    assert run(FT.cutoff(2, program)) == (nothing, ["a", "b"])  #115 (line in Coconut source)
    assert run(FT.intersperseT(Say("-", ()), program)) == (1, ["a", "-", "b", "-", "c"])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_steps)  #109 (line in Coconut source)


def test_join_free_t() -> None:  #119 (line in Coconut source)
    program = (bind)(FT.liftF([1, 2]), (lambda x: (seqM)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))), FT.liftF([x, x * 10]))))  #120 (line in Coconut source)
    joined, effects_run = runState(FT.joinFreeT(program), [])  #121 (line in Coconut source)
    assert effects_run == [1, 2]  #122 (line in Coconut source)
    assert F.retract(joined) == [1, 10, 2, 20]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_join_free_t)  #119 (line in Coconut source)


def test_free_t_retract() -> None:  #126 (line in Coconut source)
    program = (bind)(FT.liftF([1, 2]), (lambda x: FT.liftF([x, x * 10])))  #127 (line in Coconut source)
    assert F.retract((bind)(F.liftF([1, 2]), (lambda x: F.liftF([x, x * 10])))) == [1, 10, 2, 20]  #128 (line in Coconut source)
    assert unIO(FT.iterT(lambda io: (bind)(io, ident), (bind)(FT.liftF(IO(lambda: 3)), (lambda x: FT.liftF(IO(lambda: x + 1)))))) == 4  #129 (line in Coconut source)
    assert (isinstance)(program, FT.FreeT)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_retract)  #126 (line in Coconut source)


def test_free_t_is_stack_safe() -> None:  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def count_down(n: int) -> T.Any:  #134 (line in Coconut source)
        return _coconut_tail_call_of((bind))(FT.liftF(Identity(n)), (lambda k: count_down(k - 1) if k > 0 else pure("done")))  #135 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, {"int": lambda: int, "T": lambda: T})  #134 (line in Coconut source)


    assert unIO(FT.iterT(lambda fx: (bind)(IO(lambda: ()), (lambda _: fx.runIdentity)), count_down(3000))) == "done"  #137 (line in Coconut source)
    left = reduce(lambda m, _: (bind)(m, (lambda x: FT.FreeT.__pure__(x + 1))), range(3000), FT.liftF(Identity(0)))  #138 (line in Coconut source)
    assert unIO(FT.iterT(((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), left)) == 3000  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_t_is_stack_safe)  #133 (line in Coconut source)


def test_free_functions() -> None:  #142 (line in Coconut source)
    program = (bind)(F.liftF(Say("a", ())), (lambda _: F.liftF(Say("b", 5))))  #143 (line in Coconut source)
    assert F.iter(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), F.cutoff(3, program)) == Just(5)  #144 (line in Coconut source)
    assert F.iter(((lambda _coconut_obj: _coconut_obj.rest) if TYPE_CHECKING else _coconut.operator.attrgetter("rest")), F.cutoff(1, program)) == nothing  #145 (line in Coconut source)
    assert runState(FT.iterT(_coconut_partial(run_with, ""), F.toFreeT(program)), []) == (5, ["a", "b"])  #146 (line in Coconut source)
    counted = F.unfoldM(lambda n: IO(lambda: Right([n - 1, n - 2]) if n > 1 else Left(n)), 5)  #147 (line in Coconut source)
    assert F.iter(sum, unIO(counted)) == 5  #148 (line in Coconut source)


# IterT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_functions)  #142 (line in Coconut source)


@do  #154 (line in Coconut source)
async def collatz(n: int) -> T.Any:  #155 (line in Coconut source)
    await I.step  #156 (line in Coconut source)
    return pure(n) if n == 1 else collatz(3 * n + 1 if n % 2 else n // 2)  #157 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(collatz)  #154 (line in Coconut source)


def test_iter() -> None:  #160 (line in Coconut source)
    assert runIdentity(I.retract(collatz(6))) == 1  #161 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(10, collatz(6)))) == Just(1)  #162 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(8, collatz(6)))) == nothing  #163 (line in Coconut source)
    assert runIdentity(I.retract(I.cutoff(500, I.never))) == nothing  #164 (line in Coconut source)
    assert runIdentity(I.retract(I.interleave([collatz(6), collatz(1), I.delay(lambda: pure("x"))]))) == [1, 1, "x"]  #165 (line in Coconut source)
    assert runIdentity(I.retract(I.race([I.never, collatz(6)]))) == 1  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_iter)  #160 (line in Coconut source)


def test_until_just() -> None:  #169 (line in Coconut source)
    ref = unIO(newIORef(0))  #170 (line in Coconut source)
    poll = (bind)((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)), (lambda n: pure(Just(n) if n == 3 else nothing)))  #171 (line in Coconut source)
    assert unIO(I.retract(I.untilJust(poll))) == 3  #172 (line in Coconut source)


# Cofree:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_until_just)  #169 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _values(w: T.Any) -> T.List[T.Any]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(toList_)(w)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def nats() -> Cofree[int]:  #181 (line in Coconut source)
    return _coconut_tail_call_of(coiter)(lambda n: Identity(n + 1), 0)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nats)  #181 (line in Coconut source)


def stream_take(n: int, w: Cofree[T.Any]) -> T.List[T.Any]:  #184 (line in Coconut source)
    return ((list)((map)(((lambda _coconut_obj: _coconut_obj.head) if TYPE_CHECKING else _coconut.operator.attrgetter("head")), _coconut_iter_getitem(iterate((_coconut_forward_compose(unwrap, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))))), w), _coconut.slice(None, n)))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream_take)  #184 (line in Coconut source)


def test_cofree_streams() -> None:  #192 (line in Coconut source)
    assert stream_take(4, nats()) == [0, 1, 2, 3]  #193 (line in Coconut source)
    assert stream_take(4, fmap((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), nats())) == [0, 1, 4, 9]  #194 (line in Coconut source)
    assert stream_take(3, (_coconut_op_U3d_U3e_U3e)(nats(), (lambda w: sum(stream_take(3, w))))) == [3, 6, 9]  #195 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, Identity((b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #196 (line in Coconut source)
    else:  #196 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #196 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
            _coconut_match_check_1 = False  #196 (line in Coconut source)
            _coconut_match_temp_4 = False  #196 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                a = _coconut_sentinel  #196 (line in Coconut source)
                b = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #196 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #196 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #196 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_5[1]  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #196 (line in Coconut source)
                    a = _coconut_match_set_name_a  #196 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #196 (line in Coconut source)
                    b = _coconut_match_set_name_b  #196 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_4):  #196 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert stream_take(3, cofree_unfold((def ((a, b)) => (a, Identity((b, a + b)))), (0, 1))) == [0, 1, 1]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
            if _coconut_match_check_1 is False:  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('assert stream_take(3, cofree_unfold((def ((a, b)) => (a, Identity((b, a + b)))), (0, 1))) == [0, 1, 1]', _coconut_match_args)  #196 (line in Coconut source)
            return (a, Identity((b, a + b)))  #196 (line in Coconut source)

    assert stream_take(3, cofree_unfold((((lambda _coconut_lambda_arg_0: ([((a, Identity((b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (0, 1))) == [0, 1, 1]  #196 (line in Coconut source)
    assert repr(nats()) == "Cofree(0, ...)"  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree_streams)  #192 (line in Coconut source)


def test_cofree_trees() -> None:  #200 (line in Coconut source)
    tree = coiter(lambda n: [n - 1, n - 2] if n > 1 else [], 3)  #201 (line in Coconut source)
    assert toList_(T.cast(T.Any, tree)) == [3, 2, 1, 0, 1]  #202 (line in Coconut source)
    assert tree == coiter(lambda n: [n - 1, n - 2] if n > 1 else [], 3)  #203 (line in Coconut source)
    assert (fmap)(toList_, traverse(lambda x: Just(x + 1), tree)) == Just([4, 3, 2, 1, 2])  #204 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x else nothing, tree) == nothing  #205 (line in Coconut source)
    assert (_values)(leaves(lambda x: Identity(-x), tree).runIdentity) == [3, 2, -1, 0, -1]  #206 (line in Coconut source)
    assert (_values)(shoots(lambda x: Identity(-x), tree).runIdentity) == [-3, -2, 1, 0, 1]  #207 (line in Coconut source)
    assert (_values)(hoistCofree(lambda xs: xs[:1], tree)) == [3, 2, 1]  #208 (line in Coconut source)
    assert (fmap)(toList_, unfoldM(lambda n: Just((n, [n - 1,] if n else [])), 2)) == Just([2, 1, 0])  #209 (line in Coconut source)
    _coconut_match_to_0 = tree  #210 (line in Coconut source)
    _coconut_match_check_2 = False  #210 (line in Coconut source)
    _coconut_match_temp_6 = False  #210 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #210 (line in Coconut source)
    _coconut_match_set_name_y = _coconut_sentinel  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        x = _coconut_sentinel  #210 (line in Coconut source)
        y = _coconut_sentinel  #210 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Cofree):  #210 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_to_0, Cofree, 'Cofree', 2)  #210 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #210 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #210 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #210 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #210 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)  #210 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Cofree):  #210 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Cofree, 'Cofree', 2)  #210 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[0]  #210 (line in Coconut source)
                        _coconut_match_check_2 = True  #210 (line in Coconut source)
    if _coconut_match_check_2:  #210 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #210 (line in Coconut source)
            x = _coconut_match_set_name_x  #210 (line in Coconut source)
        if _coconut_match_set_name_y is not _coconut_sentinel:  #210 (line in Coconut source)
            y = _coconut_match_set_name_y  #210 (line in Coconut source)
    if _coconut_match_check_2 and (_coconut_match_temp_6):  #210 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Cofree(x, [Cofree(y, _), _]) in tree:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)
    if _coconut_match_check_2:  #210 (line in Coconut source)
        assert (x, y) == (3, 2)  #211 (line in Coconut source)
    else:  #212 (line in Coconut source)
        assert False  #213 (line in Coconut source)


# Comonads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree_trees)  #200 (line in Coconut source)


def test_comonad_apply() -> None:  #219 (line in Coconut source)
    assert liftW2((_coconut.operator.add), Env("a", 1), Env("b", 2)) == Env("ab", 3)  #220 (line in Coconut source)
    assert (_coconut_op_U3c_U40_U3e)(Env("a", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Env("b", 2)) == Env("ab", 3)  #221 (line in Coconut source)
    assert (_coconut_op_U40_U3e)(Env("a", 0), Env("b", 2)) == Env("ab", 2)  #222 (line in Coconut source)
    pair = liftW2(lambda x, y: (x, y), store((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), "a"), store((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), "b"))  #223 (line in Coconut source)
    assert (pos(pair), extract(pair)) == ("ab", ("ab!", "abab"))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_apply)  #219 (line in Coconut source)


def test_wfix_is_a_spreadsheet() -> None:  #227 (line in Coconut source)
    sheet = {"price": lambda _: 20, "count": lambda _: 3, "total": lambda w: peek("price", w) * peek("count", w), "taxed": lambda w: peek("total", w) * 1.1}  #228 (line in Coconut source)
    assert wfix(store(sheet.__getitem__, "total")) == 60  #234 (line in Coconut source)
    assert round(wfix(store(sheet.__getitem__, "taxed"))) == 66  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wfix_is_a_spreadsheet)  #227 (line in Coconut source)


def test_cokleisli() -> None:  #238 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_lambda_1 = (lambda ne: (sum(toList(ne))))  #239 (line in Coconut source)
    else:  #239 (line in Coconut source)
        def _coconut_lambda_1(ne):  #239 (line in Coconut source)
            return sum(toList(ne))  #239 (line in Coconut source)

    total = Cokleisli(((lambda ne: (sum(toList(ne)))) if TYPE_CHECKING else _coconut_lambda_1))  #239 (line in Coconut source)
    if TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_lambda_2 = (lambda ne: (max(toList(ne))))  #240 (line in Coconut source)
    else:  #240 (line in Coconut source)
        def _coconut_lambda_2(ne):  #240 (line in Coconut source)
            return max(toList(ne))  #240 (line in Coconut source)

    biggest = Cokleisli(((lambda ne: (max(toList(ne)))) if TYPE_CHECKING else _coconut_lambda_2))  #240 (line in Coconut source)
    assert total.runCokleisli(NonEmpty(1, [2, 3])) == 6  #241 (line in Coconut source)
    assert total.__andThen__(biggest).runCokleisli(NonEmpty(1, [2, 3])) == 6  #242 (line in Coconut source)
    assert ((bind)((_coconut_op_U3c_U24_U3e)((lambda x: lambda y: (x, y)), total), (lambda f: fmap(f, biggest)))).runCokleisli(NonEmpty(1, [2, 3])) == (6, 3)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cokleisli)  #238 (line in Coconut source)


def test_comonad_transformers() -> None:  #246 (line in Coconut source)
    w = EnvT("env", NonEmpty(1, [2, 3]))  #247 (line in Coconut source)
    assert extract(w) == 1  #248 (line in Coconut source)
    assert ask(w) == "env"  #249 (line in Coconut source)
    assert asks(len, local((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), w)) == 4  #250 (line in Coconut source)
    assert lower(extend(lambda v: (ask(v), sum(toList(lower(v)))), w)) == NonEmpty(("env", 6), [("env", 5), ("env", 3)])  #251 (line in Coconut source)
    assert cohoist(_coconut_base_compose(extract, (Identity, 0, False)), w) == EnvT("env", Identity(1))  #252 (line in Coconut source)
    s = StoreT(NonEmpty((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())),]), 5)  #253 (line in Coconut source)
    assert (extract(s), pos(s), peek(1, s), peeks((_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())), s)) == (6, 5, 2, 5)  #254 (line in Coconut source)
    assert lower(s) == NonEmpty(6, [10,])  #255 (line in Coconut source)
    assert lower(extend(lambda v: extract(v) + pos(v), s)) == NonEmpty(11, [15,])  #256 (line in Coconut source)
    assert extract(seek(0, s)) == 1  #257 (line in Coconut source)
    assert experiment((lambda x: [x, x + 1]), T.cast(T.Any, s)) == [6, 7]  #258 (line in Coconut source)
    t = TracedT(Identity(ident))  #259 (line in Coconut source)
    assert trace("ab", t) == "ab"  #260 (line in Coconut source)
    assert trace("b", extend(_coconut_partial(trace, "a"), t)) == "ba"  #261 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        _coconut_lambda_3 = (lambda m: ((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))))  #262 (line in Coconut source)
    else:  #262 (line in Coconut source)
        def _coconut_lambda_3(m):  #262 (line in Coconut source)
            return (_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ()))  #262 (line in Coconut source)

    assert (trace)("x", (_coconut_op_U3c_U40_U3e)(Traced(((lambda m: ((_coconut_complex_partial(_coconut.operator.add, {1: m}, 2, ())))) if TYPE_CHECKING else _coconut_lambda_3)), Traced(ident))) == "xx"  #262 (line in Coconut source)


# Recursion schemes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_transformers)  #246 (line in Coconut source)


def test_zygo_and_friends() -> None:  #268 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #269 (line in Coconut source)
    def is_even(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #269 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #269 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #269 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #269 (line in Coconut source)
        if not _coconut_match_check_3:  #270 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Nil)):  #270 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, R.Nil):  #270 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, R.Nil, 'R.Nil', 0)  #270 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #270 (line in Coconut source)
                            if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                _coconut_match_check_3 = True  #270 (line in Coconut source)

            if _coconut_match_check_3:  #270 (line in Coconut source)

                    return True  #270 (line in Coconut source)

        if not _coconut_match_check_3:  #271 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Cons)):  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
                _coconut_match_set_name_even = _coconut_sentinel  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                    even = _coconut_sentinel  #271 (line in Coconut source)
                if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #271 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, R.Cons):  #271 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, R.Cons, 'R.Cons', 2)  #271 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #271 (line in Coconut source)
                            _coconut_match_set_name_even = _coconut_match_temp_14[1]  #271 (line in Coconut source)
                            if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                _coconut_match_check_3 = True  #271 (line in Coconut source)
                if _coconut_match_check_3:  #271 (line in Coconut source)
                    if _coconut_match_set_name_even is not _coconut_sentinel:  #271 (line in Coconut source)
                        even = _coconut_match_set_name_even  #271 (line in Coconut source)

            if _coconut_match_check_3:  #271 (line in Coconut source)

                    return not even  #271 (line in Coconut source)


        if _coconut_match_check_3 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def is_even:', _coconut_match_args)  #269 (line in Coconut source)



    @_coconut_match_params('1 _coconut_match_arg_0')  #273 (line in Coconut source)
    def alternating(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #273 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #273 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_4:  #274 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Nil)):  #274 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
                if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #274 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, R.Nil):  #274 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, R.Nil, 'R.Nil', 0)  #274 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #274 (line in Coconut source)
                            if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                _coconut_match_check_4 = True  #274 (line in Coconut source)

            if _coconut_match_check_4:  #274 (line in Coconut source)

                    return 0  #274 (line in Coconut source)

        if not _coconut_match_check_4:  #275 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Cons)):  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
                _coconut_match_temp_17 = False  #275 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_even = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #275 (line in Coconut source)
                if TYPE_CHECKING:  #275 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                    x = _coconut_sentinel  #275 (line in Coconut source)
                    even = _coconut_sentinel  #275 (line in Coconut source)
                    total = _coconut_sentinel  #275 (line in Coconut source)
                if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #275 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, R.Cons):  #275 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, R.Cons, 'R.Cons', 2)  #275 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #275 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #275 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[1]  #275 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #275 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #275 (line in Coconut source)
                                _coconut_match_set_name_even = _coconut_match_temp_20[0]  #275 (line in Coconut source)
                                _coconut_match_set_name_total = _coconut_match_temp_20[1]  #275 (line in Coconut source)
                                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                    _coconut_match_check_4 = True  #275 (line in Coconut source)
                if _coconut_match_check_4:  #275 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #275 (line in Coconut source)
                        x = _coconut_match_set_name_x  #275 (line in Coconut source)
                    if _coconut_match_set_name_even is not _coconut_sentinel:  #275 (line in Coconut source)
                        even = _coconut_match_set_name_even  #275 (line in Coconut source)
                    if _coconut_match_set_name_total is not _coconut_sentinel:  #275 (line in Coconut source)
                        total = _coconut_match_set_name_total  #275 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_17):  #275 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def alternating:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

            if _coconut_match_check_4:  #275 (line in Coconut source)

                    return x - total if even else x + total  #275 (line in Coconut source)


        if _coconut_match_check_4 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alternating:', _coconut_match_args)  #273 (line in Coconut source)



    assert R.zygo(is_even, alternating, [1, 2, 3]) == -4  #277 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #279 (line in Coconut source)
    def sum_alg(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #279 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #279 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #279 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
        if not _coconut_match_check_5:  #280 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Nil)):  #280 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
                if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, R.Nil):  #280 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, R.Nil, 'R.Nil', 0)  #280 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_5 = True  #280 (line in Coconut source)

            if _coconut_match_check_5:  #280 (line in Coconut source)

                    return 0  #280 (line in Coconut source)

        if not _coconut_match_check_5:  #281 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], R.Cons)):  #281 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                    x = _coconut_sentinel  #281 (line in Coconut source)
                    acc = _coconut_sentinel  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, R.Cons):  #281 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, R.Cons, 'R.Cons', 2)  #281 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #281 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_24[1]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_5 = True  #281 (line in Coconut source)
                if _coconut_match_check_5:  #281 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #281 (line in Coconut source)
                        x = _coconut_match_set_name_x  #281 (line in Coconut source)
                    if _coconut_match_set_name_acc is not _coconut_sentinel:  #281 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #281 (line in Coconut source)

            if _coconut_match_check_5:  #281 (line in Coconut source)

                    return x + acc  #281 (line in Coconut source)


        if _coconut_match_check_5 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sum_alg:', _coconut_match_args)  #279 (line in Coconut source)



    assert (R.prepro((lambda layer: R.Cons(layer.head * 2, layer.tail) if (isinstance)(layer, R.Cons) else layer), sum_alg, [1, 1, 1]) == 7)  #283 (line in Coconut source)
    assert R.gcata(R.distCata, (lambda layer: sum_alg(fmap(extract, layer))), [1, 2, 3]) == 6  #289 (line in Coconut source)
    assert (R.gcata(_coconut_partial(R.distZygo, is_even), (lambda layer: alternating(fmap((lambda w: (ask(w), extract(w))), layer))), [1, 2, 3]) == -4)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zygo_and_friends)  #268 (line in Coconut source)


def fib_alg(layer: T.Any) -> int:  #296 (line in Coconut source)
    _coconut_case_match_to_0 = layer  #297 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #298 (line in Coconut source)
    _coconut_match_set_name_a = _coconut_sentinel  #298 (line in Coconut source)
    _coconut_match_set_name_b = _coconut_sentinel  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #298 (line in Coconut source)
        a = _coconut_sentinel  #298 (line in Coconut source)
        b = _coconut_sentinel  #298 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #298 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #298 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #298 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #298 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_26, Cofree):  #298 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Cofree, 'Cofree', 2)  #298 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #298 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_27[0]  #298 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27[1]  #298 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Just):  #298 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Just, 'Just', 1)  #298 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #298 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #298 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, Cofree):  #298 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Cofree, 'Cofree', 2)  #298 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #298 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_31[0]  #298 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #298 (line in Coconut source)
    if _coconut_case_match_check_0:  #298 (line in Coconut source)
        if _coconut_match_set_name_a is not _coconut_sentinel:  #298 (line in Coconut source)
            a = _coconut_match_set_name_a  #298 (line in Coconut source)
        if _coconut_match_set_name_b is not _coconut_sentinel:  #298 (line in Coconut source)
            b = _coconut_match_set_name_b  #298 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #298 (line in Coconut source)
        return a + b  #299 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #300 (line in Coconut source)
        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #300 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #300 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #300 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #300 (line in Coconut source)
                _coconut_case_match_check_0 = True  #300 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #300 (line in Coconut source)
            return 1  #301 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #302 (line in Coconut source)
        return 0  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fib_alg)  #296 (line in Coconut source)


def test_histo_futu_chrono() -> None:  #306 (line in Coconut source)
    assert R.histo(fib_alg, 30) == 832040  #307 (line in Coconut source)
    assert R.gcata(R.distHisto, fib_alg, 12) == 144  #308 (line in Coconut source)
    doubled = (lambda n: R.Nil() if n == 0 else R.Cons(n, F.Free(R.Cons(n, F.Pure(n - 1)))))  #309 (line in Coconut source)
    assert R.futu(doubled, 3) == [3, 3, 2, 2, 1, 1]  #310 (line in Coconut source)
    assert R.chrono(fib_alg, (lambda n: Just(F.Pure(n - 1)) if n else nothing), 20) == 6765  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histo_futu_chrono)  #306 (line in Coconut source)


def test_elgot() -> None:  #314 (line in Coconut source)
# the product of a list, stopping at a 0
    assert R.elgot((lambda layer: layer.head * layer.tail), (lambda xs: Left(1) if not xs else Left(0) if xs[0] == 0 else Right(R.Cons(xs[0], xs[1:]))), [2, 0, None]) == 0  #316 (line in Coconut source)
    if TYPE_CHECKING:  #321 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([([seed,] + (layer.tail if (isinstance)(layer, R.Cons) else [])) for [seed, layer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #321 (line in Coconut source)
    else:  #321 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #321 (line in Coconut source)
        def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)
            _coconut_match_check_6 = False  #321 (line in Coconut source)
            _coconut_match_temp_33 = False  #321 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #321 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                seed = _coconut_sentinel  #321 (line in Coconut source)
                layer = _coconut_sentinel  #321 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #321 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #321 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #321 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #321 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #321 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)  #321 (line in Coconut source)
                    _coconut_match_set_name_seed = _coconut_match_temp_34[0]  #321 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_34[1]  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_6 = True  #321 (line in Coconut source)
            if _coconut_match_check_6:  #321 (line in Coconut source)
                if _coconut_match_set_name_seed is not _coconut_sentinel:  #321 (line in Coconut source)
                    seed = _coconut_match_set_name_seed  #321 (line in Coconut source)
                if _coconut_match_set_name_layer is not _coconut_sentinel:  #321 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #321 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_33):  #321 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((seed, layer)) => [seed] + (layer.tail if layer `isinstance` R.Cons else [])),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #321 (line in Coconut source)
            if _coconut_match_check_6 is False:  #321 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((seed, layer)) => [seed] + (layer.tail if layer `isinstance` R.Cons else [])),', _coconut_match_args)  #321 (line in Coconut source)
            return [seed,] + (layer.tail if (isinstance)(layer, R.Cons) else [])  #321 (line in Coconut source)

    assert R.coelgot((((lambda _coconut_lambda_arg_0: ([([seed,] + (layer.tail if (isinstance)(layer, R.Cons) else [])) for [seed, layer] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), (lambda n: R.Cons(n, n - 1) if n else R.Nil()), 3) == [3, 2, 1, 0]  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elgot)  #314 (line in Coconut source)


def test_mendler_and_transverse() -> None:  #328 (line in Coconut source)
    def size(rec: T.Any, layer: T.Any) -> int:  #329 (line in Coconut source)
        return 1 + sum((rec(t) for t in layer.subForest))  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(size, None, {"T": lambda: T, "int": lambda: int})  #329 (line in Coconut source)


    assert R.mcata(size, Node(1, [Node(2, []), Node(3, [])])) == 3  #330 (line in Coconut source)

    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
    def evens(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #332 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #332 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #332 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #332 (line in Coconut source)
        if not _coconut_match_check_7:  #333 (line in Coconut source)
            if not TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #333 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], R.Cons)):  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #333 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #333 (line in Coconut source)
                if TYPE_CHECKING:  #333 (line in Coconut source)
                    x = _coconut_sentinel  #333 (line in Coconut source)
                    xs = _coconut_sentinel  #333 (line in Coconut source)
                if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, R.Cons):  #333 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, R.Cons, 'R.Cons', 2)  #333 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #333 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #333 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_36[1]  #333 (line in Coconut source)
                            if not _coconut_match_kwargs:  #333 (line in Coconut source)
                                _coconut_match_check_7 = True  #333 (line in Coconut source)
                if _coconut_match_check_7:  #333 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #333 (line in Coconut source)
                        x = _coconut_match_set_name_x  #333 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #333 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #333 (line in Coconut source)
                if _coconut_match_check_7 and not (x % 2 == 0):  #333 (line in Coconut source)
                    _coconut_match_check_7 = False  #333 (line in Coconut source)

            if _coconut_match_check_7:  #333 (line in Coconut source)

                    if TYPE_CHECKING:  #333 (line in Coconut source)
                        assert x % 2 == 0  #333 (line in Coconut source)
                    return (fmap)(_coconut_partial(R.Cons, x), xs)  #333 (line in Coconut source)

        if not _coconut_match_check_7:  #334 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], R.Nil)):  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #334 (line in Coconut source)
                if TYPE_CHECKING:  #334 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #334 (line in Coconut source)
                if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #334 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, R.Nil):  #334 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, R.Nil, 'R.Nil', 0)  #334 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #334 (line in Coconut source)
                            if not _coconut_match_kwargs:  #334 (line in Coconut source)
                                _coconut_match_check_7 = True  #334 (line in Coconut source)

            if _coconut_match_check_7:  #334 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(R.Nil())  #334 (line in Coconut source)

        if not _coconut_match_check_7:  #335 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                if not _coconut_match_kwargs:  #335 (line in Coconut source)
                    _coconut_match_check_7 = True  #335 (line in Coconut source)

            if _coconut_match_check_7:  #335 (line in Coconut source)

                    return nothing  #335 (line in Coconut source)


        if _coconut_match_check_7 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evens:', _coconut_match_args)  #332 (line in Coconut source)



    assert R.transverse(evens, [2, 4]) == Just([2, 4])  #337 (line in Coconut source)
    assert R.transverse(evens, [2, 3]) == nothing  #338 (line in Coconut source)


# LogicT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mendler_and_transverse)  #328 (line in Coconut source)


def test_logic_t() -> None:  #344 (line in Coconut source)
    noisy = (bind)(choose([1, 2, 3]), (lambda x: (bind)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ())))), (lambda _: pure(x * 10)))))  #345 (line in Coconut source)
    assert runState(observeAllT(noisy), []) == ([10, 20, 30], [1, 2, 3])  #346 (line in Coconut source)
    assert runState(observeManyT(2, noisy), []) == ([10, 20], [1, 2])  #347 (line in Coconut source)
    assert unIO(observeT((bind)(lift(IO(lambda: 5)), _coconut_forward_compose((lambda n: range(n, n + 2)), choose)))) == 5  #348 (line in Coconut source)
    assert runState(runLogicT(noisy, lambda x, rest: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), rest), pure(0)), [])[0] == 60  #349 (line in Coconut source)
    assert runLogic(choose([1, 2]), lambda x, acc: [x,] + acc, []) == [1, 2]  #350 (line in Coconut source)
    assert unIO(observeAllT(hoistLogicT(lambda m: IO(lambda: runState(m, [])[0]), noisy))) == [10, 20, 30]  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t)  #344 (line in Coconut source)


def test_logic_t_controls() -> None:  #354 (line in Coconut source)
    flip_ = (bind)((seqM)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), lift(get)), (lambda n: pure(n)))  #355 (line in Coconut source)
    assert runState(observeAllT(once((_coconut_op_U3c_U7c_U3e)(flip_, flip_))), 0) == ([1,], 1)  #356 (line in Coconut source)
    assert runState(observeAllT(ifte(flip_, lambda n: pure(("then", n)), pure("else"))), 0) == ([("then", 1),], 1)  #357 (line in Coconut source)
    assert runState(observeAllT(lnot(flip_)), 0) == ([], 1)  #358 (line in Coconut source)
    assert observeAll(ifte(choose([]), pure, pure("else"))) == ["else",]  #359 (line in Coconut source)
    try:  #360 (line in Coconut source)
        observeAll(flip_)  #361 (line in Coconut source)
    except TypeError:  #362 (line in Coconut source)
        pass  #363 (line in Coconut source)
    else:  #364 (line in Coconut source)
        assert False  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t_controls)  #354 (line in Coconut source)


def test_logic_t_is_stack_safe() -> None:  #368 (line in Coconut source)
    m = (bind)(choose(range(3000)), (lambda x: lift(IO(lambda: x))))  #369 (line in Coconut source)
    assert unIO(observeAllT(m)) == list(range(3000))  #370 (line in Coconut source)
    assert unIO(observeAllT(choose(range(3000)))) == list(range(3000))  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logic_t_is_stack_safe)  #368 (line in Coconut source)
