#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9780f604

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from __init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.State: the StateT monad transformer, which adds a
state to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class StateT(_coconut.collections.namedtuple("StateT", ('action',))):  #12 (line in Coconut source)
    """
    newtype StateT s m a = StateT {runStateT :: s -> m (a, s)}
    -- StateT(func) wraps a function from a state to an inner monadic
    --  (result, new state) pair; binds are run by a loop, so long chains
    --  of binds run in constant stack space when the inner monad is pure
    --  or stack-safe itself (like IO)
    """  #19 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('action',)  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #12 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> StateT:  #21 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: pure((x, s)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> StateT:  #23 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: StateT(lambda s: pure((func(a), s))))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: T.Any) -> StateT:  #26 (line in Coconut source)
        return _coconut_tail_call(StateT, Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> StateT:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda _: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __empty__() -> StateT:  #34 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda _: empty)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __alt__(self, other: StateT) -> StateT:  #36 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: alt(runStateT(self, s), runStateT(other, s)))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __lift__(m: T.Any) -> StateT:  #39 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: fmap(lambda a: (a, s), m))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __liftIO__(io: T.Any) -> StateT:  #42 (line in Coconut source)
        return _coconut_tail_call(StateT.__lift__, liftIO(io))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> StateT:  #44 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #45 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: catchError(runStateT(self, s), lambda e: runStateT(handler(e), s)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __state__(func: T.Any) -> StateT:  #49 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: pure(func(s)))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __local__(self, func: T.Any) -> StateT:  #51 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #52 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: local(func, runStateT(self, s)))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __listen__(self) -> StateT:  #55 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import listen  #56 (line in Coconut source)
        def _coconut_lambda_builder_0(s, **_coconut_other_locals):  #57 (line in Coconut source)
            del _coconut_other_locals  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((a, w), s2)) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, s2] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
            else:  #57 (line in Coconut source)
                @_coconut_mark_as_match  #57 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)
                    _coconut_match_temp_0 = False  #57 (line in Coconut source)
                    _coconut_match_temp_1 = False  #57 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        a = _coconut_sentinel  #57 (line in Coconut source)
                        s2 = _coconut_sentinel  #57 (line in Coconut source)
                        w = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #57 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                    if _coconut.len(_coconut_match_args) == 1:  #57 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2) and (_coconut.isinstance(_coconut_match_args[0][0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0][0]) == 2):  #57 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #57 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_args[0][0], _coconut.str_like_types)  #57 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_args[0][0][0]  #57 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_args[0][0][1]  #57 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_args[0][1]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                    if _coconut_match_check_0:  #57 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #57 (line in Coconut source)
                            a = _coconut_match_set_name_a  #57 (line in Coconut source)
                        if _coconut_match_set_name_s2 is not _coconut_sentinel:  #57 (line in Coconut source)
                            s2 = _coconut_match_set_name_s2  #57 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #57 (line in Coconut source)
                            w = _coconut_match_set_name_w  #57 (line in Coconut source)
                    if _coconut_match_check_0 and (_coconut_match_temp_0 or _coconut_match_temp_1):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'StateT(s => fmap((def (((a, s2), w)) => ((a, w), s2)), listen(runStateT(self, s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('StateT(s => fmap((def (((a, s2), w)) => ((a, w), s2)), listen(runStateT(self, s))))', _coconut_match_args)  #57 (line in Coconut source)
                    return ((a, w), s2)  #57 (line in Coconut source)

            return _coconut_lambda_0  #57 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), s2)) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, s2] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(**_coconut.locals()))), listen(runStateT(self, s))))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __pass__(self) -> StateT:  #59 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import pass_  #60 (line in Coconut source)
        def _coconut_lambda_builder_1(s, **_coconut_other_locals):  #61 (line in Coconut source)
            del _coconut_other_locals  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((a, s2), f)) for [_coconut_lambda_arg_0_0, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                @_coconut_mark_as_match  #61 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)
                    _coconut_match_temp_2 = False  #61 (line in Coconut source)
                    _coconut_match_temp_3 = False  #61 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #61 (line in Coconut source)
                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        a = _coconut_sentinel  #61 (line in Coconut source)
                        f = _coconut_sentinel  #61 (line in Coconut source)
                        s2 = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #61 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #61 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #61 (line in Coconut source)
                    if _coconut.len(_coconut_match_args) == 1:  #61 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2) and (_coconut.isinstance(_coconut_match_args[0][0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0][0]) == 2):  #61 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #61 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_args[0][0], _coconut.str_like_types)  #61 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_args[0][0][0]  #61 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_args[0][0][1]  #61 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                    if _coconut_match_check_1:  #61 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #61 (line in Coconut source)
                            a = _coconut_match_set_name_a  #61 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #61 (line in Coconut source)
                            f = _coconut_match_set_name_f  #61 (line in Coconut source)
                        if _coconut_match_set_name_s2 is not _coconut_sentinel:  #61 (line in Coconut source)
                            s2 = _coconut_match_set_name_s2  #61 (line in Coconut source)
                    if _coconut_match_check_1 and (_coconut_match_temp_2 or _coconut_match_temp_3):  #61 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'StateT(s => pass_(fmap((def (((a, f), s2)) => ((a, s2), f)), runStateT(self, s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #61 (line in Coconut source)
                        raise _coconut_FunctionMatchError('StateT(s => pass_(fmap((def (((a, f), s2)) => ((a, s2), f)), runStateT(self, s))))', _coconut_match_args)  #61 (line in Coconut source)
                    return ((a, s2), f)  #61 (line in Coconut source)

            return _coconut_lambda_1  #61 (line in Coconut source)
        return _coconut_tail_call(StateT, lambda s: pass_(fmap((((lambda _coconut_lambda_arg_0: ([(((a, s2), f)) for [_coconut_lambda_arg_0_0, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(**_coconut.locals()))), runStateT(self, s))))  #61 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return "<StateT>"  #63 (line in Coconut source)



_nullStateT: StateT = StateT(lambda s: pure((None, s)))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def asStateT(m: T.Any) -> StateT:  #69 (line in Coconut source)
    """
    asStateT :: StateT s m a -> StateT s m a
    -- resolves placeholders like pure(x) and lift(m) to StateT
    """  #73 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullStateT)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStateT)  #76 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def _run(m: StateT, s: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #77 (line in Coconut source)
    _coconut_match_to_0 = m.action  #78 (line in Coconut source)
    _coconut_match_check_2 = False  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        inner = _coconut_sentinel  #78 (line in Coconut source)
        cont = _coconut_sentinel  #78 (line in Coconut source)
    _coconut_match_temp_5 = Bind  #78 (line in Coconut source)
    _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #78 (line in Coconut source)
    _coconut_match_check_2 = True  #78 (line in Coconut source)
    if _coconut_match_check_2:  #78 (line in Coconut source)
        _coconut_match_check_2 = False  #78 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
            if (_coconut_match_temp_4) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #78 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #78 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #78 (line in Coconut source)
                if _coconut_match_temp_6:  #78 (line in Coconut source)
                    _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if (not _coconut_match_temp_4) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #78 (line in Coconut source)
                _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                _coconut_match_check_2 = False  #78 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #78 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #78 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #78 (line in Coconut source)
                        _coconut_match_check_2 = True  #78 (line in Coconut source)

                if not _coconut_match_check_2:  #78 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #78 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #78 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #78 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_7) < 2:  #78 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #78 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #78 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_7[1], _coconut_sentinel)  #78 (line in Coconut source)
                        if (_coconut_match_temp_8 is not _coconut_sentinel) and (_coconut_match_temp_9 is not _coconut_sentinel):  #78 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_8  #78 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_9  #78 (line in Coconut source)
                            _coconut_match_check_2 = True  #78 (line in Coconut source)
                    if _coconut_match_check_2:  #78 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #78 (line in Coconut source)




    if _coconut_match_check_2:  #78 (line in Coconut source)
        return _coconut_tail_call(_run, asStateT(inner), s, (cont, conts))  #79 (line in Coconut source)
    result = m.action(s)  #80 (line in Coconut source)
    if not conts:  #81 (line in Coconut source)
        return result  #82 (line in Coconut source)
    next_cont, rest = conts  #83 (line in Coconut source)
    _coconut_match_to_1 = result  #84 (line in Coconut source)
    _coconut_match_check_3 = False  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        a = _coconut_sentinel  #84 (line in Coconut source)
        new_s = _coconut_sentinel  #84 (line in Coconut source)
    _coconut_match_temp_11 = Pure  #84 (line in Coconut source)
    _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #84 (line in Coconut source)
    _coconut_match_check_3 = True  #84 (line in Coconut source)
    _coconut_match_temp_19 = False  #84 (line in Coconut source)
    _coconut_match_temp_20 = False  #84 (line in Coconut source)
    if _coconut_match_check_3:  #84 (line in Coconut source)
        _coconut_match_check_3 = False  #84 (line in Coconut source)
        if not _coconut_match_check_3 and not TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_temp_13 = False  #84 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
            if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #84 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_to_1  #84 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_12[0]) == 2):  #84 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_12[0], _coconut.str_like_types)  #84 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_12[0][0]  #84 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_12[0][1]  #84 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.len(_coconut_match_temp_12) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #84 (line in Coconut source)
                    if _coconut_match_temp_14:  #84 (line in Coconut source)
                        _coconut_match_check_3 = True  #84 (line in Coconut source)
            if _coconut_match_check_3:  #84 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                    a = _coconut_match_set_name_a  #84 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
            if _coconut_match_check_3 and (_coconut_match_temp_13):  #84 (line in Coconut source)
                _coconut_match_temp_19 = True  #84 (line in Coconut source)

        if not _coconut_match_check_3:  #84 (line in Coconut source)
            if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #84 (line in Coconut source)
                _coconut_match_check_3 = True  #84 (line in Coconut source)
            _coconut_match_temp_21 = False  #84 (line in Coconut source)
            _coconut_match_temp_22 = False  #84 (line in Coconut source)
            if _coconut_match_check_3:  #84 (line in Coconut source)
                _coconut_match_check_3 = False  #84 (line in Coconut source)
                if not _coconut_match_check_3 and not TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_temp_15 = False  #84 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
                    if (_coconut_type(_coconut_match_to_1) in _coconut_self_match_types) and (_coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_to_1) == 2):  #84 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #84 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_to_1[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_new_s = _coconut_match_to_1[1]  #84 (line in Coconut source)
                        _coconut_match_check_3 = True  #84 (line in Coconut source)
                    if _coconut_match_check_3:  #84 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                            a = _coconut_match_set_name_a  #84 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
                    if _coconut_match_check_3 and (_coconut_match_temp_15):  #84 (line in Coconut source)
                        _coconut_match_temp_21 = True  #84 (line in Coconut source)

                if not _coconut_match_check_3:  #84 (line in Coconut source)
                    _coconut_match_temp_18 = False  #84 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #84 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #84 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #84 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) < 1:  #84 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #84 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_16[0], _coconut_sentinel)  #84 (line in Coconut source)
                        if (_coconut_match_temp_17 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_17) == 2):  #84 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #84 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_new_s = _coconut_match_temp_17[1]  #84 (line in Coconut source)
                            _coconut_match_check_3 = True  #84 (line in Coconut source)
                    if _coconut_match_check_3:  #84 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                            a = _coconut_match_set_name_a  #84 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
                    if _coconut_match_check_3 and (_coconut_match_temp_18):  #84 (line in Coconut source)
                        _coconut_match_temp_22 = True  #84 (line in Coconut source)


            if _coconut_match_check_3 and (_coconut_match_temp_21 or _coconut_match_temp_22):  #84 (line in Coconut source)
                _coconut_match_temp_20 = True  #84 (line in Coconut source)


    if _coconut_match_check_3 and (_coconut_match_temp_19 or _coconut_match_temp_20):  #84 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
    if _coconut_match_check_3:  #84 (line in Coconut source)
        return _coconut_tail_call(_run, asStateT(next_cont(a)), new_s, rest)  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_mark_as_match  #86 (line in Coconut source)
    def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        _coconut_match_check_4 = False  #86 (line in Coconut source)
        _coconut_match_temp_23 = False  #86 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #86 (line in Coconut source)
        _coconut_match_set_name_s2 = _coconut_sentinel  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            a = _coconut_sentinel  #86 (line in Coconut source)
            s2 = _coconut_sentinel  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #86 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #86 (line in Coconut source)
                _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #86 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0][0]  #86 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_4 = True  #86 (line in Coconut source)
        if _coconut_match_check_4:  #86 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #86 (line in Coconut source)
                a = _coconut_match_set_name_a  #86 (line in Coconut source)
            if _coconut_match_set_name_s2 is not _coconut_sentinel:  #86 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #86 (line in Coconut source)
        if _coconut_match_check_4 and (_coconut_match_temp_23):  #86 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
        if _coconut_match_check_4 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))', _coconut_match_args)  #86 (line in Coconut source)
        return _coconut_tail_call(_run, asStateT(next_cont(a)), s2, rest)  #86 (line in Coconut source)

    return _coconut_tail_call((bind), result, (_coconut_lambda_2))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def runStateT(m: T.Any, s: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    runStateT :: StateT s m a -> s -> m (a, s)
    """  #92 (line in Coconut source)
    return _coconut_tail_call(_run, asStateT(m), s, ())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateT)  #95 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def evalStateT(m: T.Any, s: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    evalStateT :: Monad m => StateT s m a -> s -> m a
    """  #99 (line in Coconut source)
    return _coconut_tail_call(fmap, _coconut.operator.itemgetter((0)), runStateT(m, s))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateT)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def execStateT(m: T.Any, s: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    execStateT :: Monad m => StateT s m a -> s -> m s
    """  #106 (line in Coconut source)
    return _coconut_tail_call(fmap, _coconut.operator.itemgetter((1)), runStateT(m, s))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateT)  #109 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> StateT:  #110 (line in Coconut source)
    """
    state :: Monad m => (s -> (a, s)) -> StateT s m a
    """  #113 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda s: pure(func(s)))  #114 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #: get :: Monad m => StateT s m s  #117 (line in Coconut source)

get: StateT = StateT(lambda s: pure((s, s)))  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def put(s: T.Any) -> StateT:  #121 (line in Coconut source)
    """
    put :: Monad m => s -> StateT s m ()
    """  #124 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda _: pure(((), s)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #127 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #128 (line in Coconut source)
    """
    modify :: Monad m => (s -> s) -> StateT s m ()
    """  #131 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda s: pure(((), func(s))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #134 (line in Coconut source)

modify_ = modify  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #138 (line in Coconut source)
    """
    gets :: Monad m => (s -> a) -> StateT s m a
    """  #141 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda s: pure((func(s), s)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def mapStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #145 (line in Coconut source)
    """
    mapStateT :: (m (a, s) -> n (b, s)) -> StateT s m a -> StateT s n b
    """  #148 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda s: func(runStateT(m, s)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateT)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def withStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #152 (line in Coconut source)
    """
    withStateT :: (s -> s) -> StateT s m a -> StateT s m a
    """  #155 (line in Coconut source)
    return _coconut_tail_call(StateT, lambda s: runStateT(m, func(s)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStateT)  #158 (line in Coconut source)

__all__ = ["StateT", "asStateT", "runStateT", "evalStateT", "execStateT", "state", "get", "put", "modify", "modify_", "gets", "mapStateT", "withStateT"]  #159 (line in Coconut source)
