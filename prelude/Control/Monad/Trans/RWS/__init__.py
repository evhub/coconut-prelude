#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae55ba1f

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from __init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.RWS: the RWST monad transformer, which combines
ReaderT, WriterT, and StateT over an inner monad.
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
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class RWST(_coconut.collections.namedtuple("RWST", ('action',))):  #12 (line in Coconut source)
    """
    newtype RWST r w s m a = RWST {runRWST :: r -> s -> m (a, s, w)}
    -- RWST(func) wraps a function from an environment and a state to an
    --  inner monadic (result, new state, output) triple; binds are run by
    --  a loop, so long chains of binds run in constant stack space when
    --  the inner monad is pure or stack-safe itself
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
    def __pure__(x: T.Any) -> RWST:  #21 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: pure((x, s, mempty)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> RWST:  #23 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: RWST(lambda r, s: pure((func(a), s, mempty))))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: T.Any) -> RWST:  #26 (line in Coconut source)
        return _coconut_tail_call(RWST, Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> RWST:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __lift__(m: T.Any) -> RWST:  #34 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: fmap(lambda a: (a, s, mempty), m))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __liftIO__(io: T.Any) -> RWST:  #37 (line in Coconut source)
        return _coconut_tail_call(RWST.__lift__, liftIO(io))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __state__(func: T.Any) -> RWST:  #40 (line in Coconut source)
        def _coconut_lambda_builder_0(r, s, **_coconut_other_locals):  #40 (line in Coconut source)
            del _coconut_other_locals  #40 (line in Coconut source)
            @_coconut_mark_as_match  #40 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
                _coconut_match_check_0 = False  #40 (line in Coconut source)
                _coconut_match_temp_0 = False  #40 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    a = _coconut_sentinel  #40 (line in Coconut source)
                    s2 = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #40 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #40 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #40 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #40 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #40 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #40 (line in Coconut source)
                        a = _coconut_match_set_name_a  #40 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #40 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #40 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #40 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __state__(func: T.Any) -> RWST = RWST((r, s) => pure(func(s) |> (def ((a, s2)) => (a, s2, mempty))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)
                if _coconut_match_check_0 is False:  #40 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __state__(func: T.Any) -> RWST = RWST((r, s) => pure(func(s) |> (def ((a, s2)) => (a, s2, mempty))))', _coconut_match_args)  #40 (line in Coconut source)
                return (a, s2, mempty)  #40 (line in Coconut source)

            return _coconut_lambda_0  #40 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: pure(((_coconut_lambda_builder_0(**_coconut.locals())))(func(s))))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __reader__(func: T.Any) -> RWST:  #43 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: pure((func(r), s, mempty)))  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> RWST:  #46 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: pure((aw[0], s, aw[1])))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __local__(self, func: T.Any) -> RWST:  #48 (line in Coconut source)
        return _coconut_tail_call(local, func, self)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __listen__(self) -> RWST:  #50 (line in Coconut source)
        return _coconut_tail_call(listen, self)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __pass__(self) -> RWST:  #52 (line in Coconut source)
        def _coconut_lambda_builder_1(r, s, **_coconut_other_locals):  #53 (line in Coconut source)
            del _coconut_other_locals  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, s2, f(w))) for [_coconut_lambda_arg_0_0, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                @_coconut_mark_as_match  #53 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
                    _coconut_match_check_1 = False  #53 (line in Coconut source)
                    _coconut_match_temp_1 = False  #53 (line in Coconut source)
                    _coconut_match_temp_2 = False  #53 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #53 (line in Coconut source)
                    if TYPE_CHECKING:  #53 (line in Coconut source)
                        a = _coconut_sentinel  #53 (line in Coconut source)
                        f = _coconut_sentinel  #53 (line in Coconut source)
                        s2 = _coconut_sentinel  #53 (line in Coconut source)
                        w = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #53 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
                    if _coconut.len(_coconut_match_args) == 1:  #53 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3) and (_coconut.isinstance(_coconut_match_args[0][0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0][0]) == 2):  #53 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #53 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_args[0][0], _coconut.str_like_types)  #53 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_args[0][0][0]  #53 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_args[0][0][1]  #53 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #53 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_args[0][2]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
                    if _coconut_match_check_1:  #53 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #53 (line in Coconut source)
                            a = _coconut_match_set_name_a  #53 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #53 (line in Coconut source)
                            f = _coconut_match_set_name_f  #53 (line in Coconut source)
                        if _coconut_match_set_name_s2 is not _coconut_sentinel:  #53 (line in Coconut source)
                            s2 = _coconut_match_set_name_s2  #53 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #53 (line in Coconut source)
                            w = _coconut_match_set_name_w  #53 (line in Coconut source)
                    if _coconut_match_check_1 and (_coconut_match_temp_1 or _coconut_match_temp_2):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def (((a, f), s2, w)) => (a, s2, f(w))), runRWST(self, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #53 (line in Coconut source)
                        raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def (((a, f), s2, w)) => (a, s2, f(w))), runRWST(self, r, s)))', _coconut_match_args)  #53 (line in Coconut source)
                    return (a, s2, f(w))  #53 (line in Coconut source)

            return _coconut_lambda_1  #53 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([((a, s2, f(w))) for [_coconut_lambda_arg_0_0, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(**_coconut.locals()))), runRWST(self, r, s)))  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "<RWST>"  #55 (line in Coconut source)



_nullRWST: RWST = RWST(lambda r, s: pure((None, s, mempty)))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def asRWST(m: T.Any) -> RWST:  #61 (line in Coconut source)
    """
    asRWST :: RWST r w s m a -> RWST r w s m a
    -- resolves placeholders like pure(x) and lift(m) to RWST
    """  #65 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullRWST)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRWST)  #68 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def _run(m: RWST, r: T.Any, s: T.Any, w: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #69 (line in Coconut source)
    _coconut_match_to_0 = m.action  #70 (line in Coconut source)
    _coconut_match_check_2 = False  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        inner = _coconut_sentinel  #70 (line in Coconut source)
        cont = _coconut_sentinel  #70 (line in Coconut source)
    _coconut_match_temp_4 = Bind  #70 (line in Coconut source)
    _coconut_match_temp_3 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #70 (line in Coconut source)
    _coconut_match_check_2 = True  #70 (line in Coconut source)
    if _coconut_match_check_2:  #70 (line in Coconut source)
        _coconut_match_check_2 = False  #70 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #70 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #70 (line in Coconut source)
            if (_coconut_match_temp_3) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #70 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #70 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #70 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #70 (line in Coconut source)
                if _coconut_match_temp_5:  #70 (line in Coconut source)
                    _coconut_match_check_2 = True  #70 (line in Coconut source)
            if _coconut_match_check_2:  #70 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #70 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #70 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #70 (line in Coconut source)

        if not _coconut_match_check_2:  #70 (line in Coconut source)
            if (not _coconut_match_temp_3) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #70 (line in Coconut source)
                _coconut_match_check_2 = True  #70 (line in Coconut source)
            if _coconut_match_check_2:  #70 (line in Coconut source)
                _coconut_match_check_2 = False  #70 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #70 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #70 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #70 (line in Coconut source)
                        _coconut_match_check_2 = True  #70 (line in Coconut source)

                if not _coconut_match_check_2:  #70 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #70 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #70 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #70 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple):  #70 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #70 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_6) < 2:  #70 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #70 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_6[0], _coconut_sentinel)  #70 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_6[1], _coconut_sentinel)  #70 (line in Coconut source)
                        if (_coconut_match_temp_7 is not _coconut_sentinel) and (_coconut_match_temp_8 is not _coconut_sentinel):  #70 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_7  #70 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_8  #70 (line in Coconut source)
                            _coconut_match_check_2 = True  #70 (line in Coconut source)
                    if _coconut_match_check_2:  #70 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #70 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #70 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #70 (line in Coconut source)




    if _coconut_match_check_2:  #70 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(inner), r, s, w, (cont, conts))  #71 (line in Coconut source)
    result = m.action(r, s)  #72 (line in Coconut source)
    if not conts:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
        else:  #74 (line in Coconut source)
            @_coconut_mark_as_match  #74 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                _coconut_match_check_3 = False  #74 (line in Coconut source)
                _coconut_match_temp_9 = False  #74 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut_sentinel  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    a = _coconut_sentinel  #74 (line in Coconut source)
                    s2 = _coconut_sentinel  #74 (line in Coconut source)
                    w2 = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #74 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #74 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #74 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #74 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #74 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #74 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_match_args[0][2]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_3 = True  #74 (line in Coconut source)
                if _coconut_match_check_3:  #74 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #74 (line in Coconut source)
                        a = _coconut_match_set_name_a  #74 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #74 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #74 (line in Coconut source)
                    if _coconut_match_set_name_w2 is not _coconut_sentinel:  #74 (line in Coconut source)
                        w2 = _coconut_match_set_name_w2  #74 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_9):  #74 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                if _coconut_match_check_3 is False:  #74 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)', _coconut_match_args)  #74 (line in Coconut source)
                return (a, s2, mappend(w, w2))  #74 (line in Coconut source)

        return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), result)  #74 (line in Coconut source)
    next_cont, rest = conts  #75 (line in Coconut source)
    _coconut_match_to_1 = result  #76 (line in Coconut source)
    _coconut_match_check_4 = False  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        a = _coconut_sentinel  #76 (line in Coconut source)
        new_s = _coconut_sentinel  #76 (line in Coconut source)
        new_w = _coconut_sentinel  #76 (line in Coconut source)
    _coconut_match_temp_11 = Pure  #76 (line in Coconut source)
    _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #76 (line in Coconut source)
    _coconut_match_check_4 = True  #76 (line in Coconut source)
    _coconut_match_temp_19 = False  #76 (line in Coconut source)
    _coconut_match_temp_20 = False  #76 (line in Coconut source)
    if _coconut_match_check_4:  #76 (line in Coconut source)
        _coconut_match_check_4 = False  #76 (line in Coconut source)
        if not _coconut_match_check_4 and not TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_temp_13 = False  #76 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_new_w = _coconut_sentinel  #76 (line in Coconut source)
            if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #76 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_to_1  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_12[0]) == 3):  #76 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_12[0], _coconut.str_like_types)  #76 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_12[0][0]  #76 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_12[0][1]  #76 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_match_temp_12[0][2]  #76 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.len(_coconut_match_temp_12) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #76 (line in Coconut source)
                    if _coconut_match_temp_14:  #76 (line in Coconut source)
                        _coconut_match_check_4 = True  #76 (line in Coconut source)
            if _coconut_match_check_4:  #76 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                    a = _coconut_match_set_name_a  #76 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #76 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #76 (line in Coconut source)
                if _coconut_match_set_name_new_w is not _coconut_sentinel:  #76 (line in Coconut source)
                    new_w = _coconut_match_set_name_new_w  #76 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_13):  #76 (line in Coconut source)
                _coconut_match_temp_19 = True  #76 (line in Coconut source)

        if not _coconut_match_check_4:  #76 (line in Coconut source)
            if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #76 (line in Coconut source)
                _coconut_match_check_4 = True  #76 (line in Coconut source)
            _coconut_match_temp_21 = False  #76 (line in Coconut source)
            _coconut_match_temp_22 = False  #76 (line in Coconut source)
            if _coconut_match_check_4:  #76 (line in Coconut source)
                _coconut_match_check_4 = False  #76 (line in Coconut source)
                if not _coconut_match_check_4 and not TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_temp_15 = False  #76 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_sentinel  #76 (line in Coconut source)
                    if (_coconut_type(_coconut_match_to_1) in _coconut_self_match_types) and (_coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_to_1) == 3):  #76 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #76 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_to_1[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_new_s = _coconut_match_to_1[1]  #76 (line in Coconut source)
                        _coconut_match_set_name_new_w = _coconut_match_to_1[2]  #76 (line in Coconut source)
                        _coconut_match_check_4 = True  #76 (line in Coconut source)
                    if _coconut_match_check_4:  #76 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                            a = _coconut_match_set_name_a  #76 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #76 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #76 (line in Coconut source)
                        if _coconut_match_set_name_new_w is not _coconut_sentinel:  #76 (line in Coconut source)
                            new_w = _coconut_match_set_name_new_w  #76 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_15):  #76 (line in Coconut source)
                        _coconut_match_temp_21 = True  #76 (line in Coconut source)

                if not _coconut_match_check_4:  #76 (line in Coconut source)
                    _coconut_match_temp_18 = False  #76 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_sentinel  #76 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #76 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #76 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #76 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #76 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) < 1:  #76 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #76 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_16[0], _coconut_sentinel)  #76 (line in Coconut source)
                        if (_coconut_match_temp_17 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_17) == 3):  #76 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #76 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #76 (line in Coconut source)
                            _coconut_match_set_name_new_s = _coconut_match_temp_17[1]  #76 (line in Coconut source)
                            _coconut_match_set_name_new_w = _coconut_match_temp_17[2]  #76 (line in Coconut source)
                            _coconut_match_check_4 = True  #76 (line in Coconut source)
                    if _coconut_match_check_4:  #76 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                            a = _coconut_match_set_name_a  #76 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #76 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #76 (line in Coconut source)
                        if _coconut_match_set_name_new_w is not _coconut_sentinel:  #76 (line in Coconut source)
                            new_w = _coconut_match_set_name_new_w  #76 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_18):  #76 (line in Coconut source)
                        _coconut_match_temp_22 = True  #76 (line in Coconut source)


            if _coconut_match_check_4 and (_coconut_match_temp_21 or _coconut_match_temp_22):  #76 (line in Coconut source)
                _coconut_match_temp_20 = True  #76 (line in Coconut source)


    if _coconut_match_check_4 and (_coconut_match_temp_19 or _coconut_match_temp_20):  #76 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s, new_w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
    if _coconut_match_check_4:  #76 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(next_cont(a)), r, new_s, mappend(w, new_w), rest)  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_mark_as_match  #78 (line in Coconut source)
    def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        _coconut_match_check_5 = False  #78 (line in Coconut source)
        _coconut_match_temp_23 = False  #78 (line in Coconut source)
        _coconut_match_set_name_a2 = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_set_name_s3 = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_set_name_w3 = _coconut_sentinel  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            a2 = _coconut_sentinel  #78 (line in Coconut source)
            s3 = _coconut_sentinel  #78 (line in Coconut source)
            w3 = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #78 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #78 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #78 (line in Coconut source)
                _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #78 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut_match_args[0][0]  #78 (line in Coconut source)
                _coconut_match_set_name_s3 = _coconut_match_args[0][1]  #78 (line in Coconut source)
                _coconut_match_set_name_w3 = _coconut_match_args[0][2]  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_5 = True  #78 (line in Coconut source)
        if _coconut_match_check_5:  #78 (line in Coconut source)
            if _coconut_match_set_name_a2 is not _coconut_sentinel:  #78 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #78 (line in Coconut source)
            if _coconut_match_set_name_s3 is not _coconut_sentinel:  #78 (line in Coconut source)
                s3 = _coconut_match_set_name_s3  #78 (line in Coconut source)
            if _coconut_match_set_name_w3 is not _coconut_sentinel:  #78 (line in Coconut source)
                w3 = _coconut_match_set_name_w3  #78 (line in Coconut source)
        if _coconut_match_check_5 and (_coconut_match_temp_23):  #78 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_match_check_5 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))', _coconut_match_args)  #78 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest)  #78 (line in Coconut source)

    return _coconut_tail_call((bind), result, (_coconut_lambda_3))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #80 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def runRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    runRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, s, w)
    """  #84 (line in Coconut source)
    return _coconut_tail_call(_run, asRWST(m), r, s, mempty, ())  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWST)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def evalRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    evalRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, w)
    """  #91 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        @_coconut_mark_as_match  #92 (line in Coconut source)
        def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
            _coconut_match_check_6 = False  #92 (line in Coconut source)
            _coconut_match_temp_24 = False  #92 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #92 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                a = _coconut_sentinel  #92 (line in Coconut source)
                w = _coconut_sentinel  #92 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #92 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #92 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #92 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #92 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #92 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][2]  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_6 = True  #92 (line in Coconut source)
            if _coconut_match_check_6:  #92 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #92 (line in Coconut source)
                    a = _coconut_match_set_name_a  #92 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #92 (line in Coconut source)
                    w = _coconut_match_set_name_w  #92 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_24):  #92 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
            if _coconut_match_check_6 is False:  #92 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))', _coconut_match_args)  #92 (line in Coconut source)
            return (a, w)  #92 (line in Coconut source)

    return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), runRWST(m, r, s))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWST)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def execRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    execRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (s, w)
    """  #98 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        @_coconut_mark_as_match  #99 (line in Coconut source)
        def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
            _coconut_match_check_7 = False  #99 (line in Coconut source)
            _coconut_match_temp_25 = False  #99 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                s2 = _coconut_sentinel  #99 (line in Coconut source)
                w = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #99 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #99 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #99 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #99 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #99 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][2]  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_7 = True  #99 (line in Coconut source)
            if _coconut_match_check_7:  #99 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #99 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #99 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #99 (line in Coconut source)
                    w = _coconut_match_set_name_w  #99 (line in Coconut source)
            if _coconut_match_check_7 and (_coconut_match_temp_25):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
            if _coconut_match_check_7 is False:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))', _coconut_match_args)  #99 (line in Coconut source)
            return (s2, w)  #99 (line in Coconut source)

    return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), runRWST(m, r, s))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWST)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def rws(func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> RWST:  #102 (line in Coconut source)
    """
    rws :: (Monoid w, Monad m) => (r -> s -> (a, s, w)) -> RWST r w s m a
    """  #105 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(func(r, s)))  #106 (line in Coconut source)


# Reader operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rws)  #: ask :: (Monoid w, Monad m) => RWST r w s m r  #111 (line in Coconut source)

ask: RWST = RWST(lambda r, s: pure((r, s, mempty)))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #115 (line in Coconut source)
    """
    asks :: (Monoid w, Monad m) => (r -> a) -> RWST r w s m a
    """  #118 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure((func(r), s, mempty)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #122 (line in Coconut source)
    """
    local :: (r -> r) -> RWST r w s m a -> RWST r w s m a
    """  #125 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: runRWST(m, func(r), s))  #126 (line in Coconut source)


# Writer operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #131 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def tell(w: T.Any) -> RWST:  #132 (line in Coconut source)
    """
    tell :: Monad m => w -> RWST r w s m ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(((), s, w)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def listen(m: T.Any) -> RWST:  #139 (line in Coconut source)
    """
    listen :: Monad m => RWST r w s m a -> RWST r w s m (a, w)
    """  #142 (line in Coconut source)
    def _coconut_lambda_builder_2(r, s, **_coconut_other_locals):  #143 (line in Coconut source)
        del _coconut_other_locals  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #143 (line in Coconut source)
        else:  #143 (line in Coconut source)
            @_coconut_mark_as_match  #143 (line in Coconut source)
            def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
                _coconut_match_check_8 = False  #143 (line in Coconut source)
                _coconut_match_temp_26 = False  #143 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    a = _coconut_sentinel  #143 (line in Coconut source)
                    s2 = _coconut_sentinel  #143 (line in Coconut source)
                    w = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #143 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #143 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #143 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #143 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #143 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #143 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #143 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #143 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][2]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_8 = True  #143 (line in Coconut source)
                if _coconut_match_check_8:  #143 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #143 (line in Coconut source)
                        a = _coconut_match_set_name_a  #143 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #143 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #143 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #143 (line in Coconut source)
                        w = _coconut_match_set_name_w  #143 (line in Coconut source)
                if _coconut_match_check_8 and (_coconut_match_temp_26):  #143 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
                if _coconut_match_check_8 is False:  #143 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))', _coconut_match_args)  #143 (line in Coconut source)
                return ((a, w), s2, w)  #143 (line in Coconut source)

        return _coconut_lambda_6  #143 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(**_coconut.locals()))), runRWST(m, r, s)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #146 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> RWST r w s m a -> RWST r w s m a
    """  #149 (line in Coconut source)
    def _coconut_lambda_builder_3(r, s, **_coconut_other_locals):  #150 (line in Coconut source)
        del _coconut_other_locals  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #150 (line in Coconut source)
        else:  #150 (line in Coconut source)
            @_coconut_mark_as_match  #150 (line in Coconut source)
            def _coconut_lambda_7(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
                _coconut_match_check_9 = False  #150 (line in Coconut source)
                _coconut_match_temp_27 = False  #150 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #150 (line in Coconut source)
                if TYPE_CHECKING:  #150 (line in Coconut source)
                    a = _coconut_sentinel  #150 (line in Coconut source)
                    s2 = _coconut_sentinel  #150 (line in Coconut source)
                    w = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #150 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #150 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #150 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #150 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #150 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #150 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #150 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #150 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][2]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_9 = True  #150 (line in Coconut source)
                if _coconut_match_check_9:  #150 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #150 (line in Coconut source)
                        a = _coconut_match_set_name_a  #150 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #150 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #150 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #150 (line in Coconut source)
                        w = _coconut_match_set_name_w  #150 (line in Coconut source)
                if _coconut_match_check_9 and (_coconut_match_temp_27):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
                if _coconut_match_check_9 is False:  #150 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))', _coconut_match_args)  #150 (line in Coconut source)
                return (a, s2, func(w))  #150 (line in Coconut source)

        return _coconut_lambda_7  #150 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(**_coconut.locals()))), runRWST(m, r, s)))  #150 (line in Coconut source)


# State operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #: get :: (Monoid w, Monad m) => RWST r w s m s  #155 (line in Coconut source)

get: RWST = RWST(lambda r, s: pure((s, s, mempty)))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def put(s: T.Any) -> RWST:  #159 (line in Coconut source)
    """
    put :: (Monoid w, Monad m) => s -> RWST r w s m ()
    """  #162 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, _: pure(((), s, mempty)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #165 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #166 (line in Coconut source)
    """
    modify :: (Monoid w, Monad m) => (s -> s) -> RWST r w s m ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(((), func(s), mempty)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #172 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #173 (line in Coconut source)
    """
    gets :: (Monoid w, Monad m) => (s -> a) -> RWST r w s m a
    """  #176 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure((func(s), s, mempty)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #179 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> RWST:  #180 (line in Coconut source)
    """
    state :: (Monoid w, Monad m) => (s -> (a, s)) -> RWST r w s m a
    """  #183 (line in Coconut source)
    def _coconut_lambda_builder_4(r, s, **_coconut_other_locals):  #184 (line in Coconut source)
        del _coconut_other_locals  #184 (line in Coconut source)
        @_coconut_tco  #184 (line in Coconut source)
        @_coconut_mark_as_match  #184 (line in Coconut source)
        def _coconut_lambda_8(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
            _coconut_match_check_10 = False  #184 (line in Coconut source)
            _coconut_match_temp_28 = False  #184 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                a = _coconut_sentinel  #184 (line in Coconut source)
                s2 = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #184 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #184 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #184 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #184 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #184 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #184 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #184 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_10 = True  #184 (line in Coconut source)
            if _coconut_match_check_10:  #184 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #184 (line in Coconut source)
                    a = _coconut_match_set_name_a  #184 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #184 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #184 (line in Coconut source)
            if _coconut_match_check_10 and (_coconut_match_temp_28):  #184 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)
            if _coconut_match_check_10 is False:  #184 (line in Coconut source)
                raise _coconut_FunctionMatchError('RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))', _coconut_match_args)  #184 (line in Coconut source)
            return _coconut_tail_call(pure, (a, s2, mempty))  #184 (line in Coconut source)

        return _coconut_lambda_8  #184 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: (((_coconut_lambda_builder_4(**_coconut.locals())))(func(s))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #186 (line in Coconut source)

__all__ = ["RWST", "asRWST", "runRWST", "evalRWST", "execRWST", "rws", "ask", "asks", "local", "tell", "listen", "censor", "get", "put", "modify", "gets", "state"]  #187 (line in Coconut source)
