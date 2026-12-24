#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ccf6404

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/RWS/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.RWS: the RWST monad transformer, which combines
ReaderT, WriterT, and StateT over an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC_reset  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #22 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_RWST(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('action',)  #29 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'RWST[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def action(self) -> 'T.Any':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_RWST(_coconut.typing.NamedTuple("RWST", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class RWST(_coconut_data_fields_RWST[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    newtype RWST r w s m a = RWST {runRWST :: r -> s -> m (a, s, w)}
    -- RWST(func) wraps a function from an environment and a state to an
    --  inner monadic (result, new state, output) triple; binds are run by
    --  a loop, so long chains of binds run in constant stack space when
    --  the inner monad is pure or stack-safe itself
    """  #36 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('action',)  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        action: T.Any  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    @staticmethod  #37 (line in Coconut source)
    def __pure__(  #38 (line in Coconut source)
        x: _coconut_typevar_B_0) -> RWST[T.Any, T.Any, T.Any, T.Any, _coconut_typevar_B_0]:  #39 (line in Coconut source)
        return RWST(  #38 (line in Coconut source)
            lambda r, s: pure((x, s, mempty)))  #39 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RWST[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: RWST(lambda r, s: pure((func(a), s, mempty))))  #43 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RWST[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> RWST[_coconut_typevar_R_0, _coconut_typevar_W_0, _coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #45 (line in Coconut source)
        return RWST(Bind(self, func))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __fail__(msg: str) -> RWST:  #51 (line in Coconut source)
        from prelude.base.classes import fail  #52 (line in Coconut source)
        return RWST(lambda r, s: fail(msg))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __lift__(m: T.Any) -> RWST:  #56 (line in Coconut source)
        return RWST(lambda r, s: fmap(lambda a: (a, s, mempty), m))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __liftIO__(io: T.Any) -> RWST:  #59 (line in Coconut source)
        return _coconut_tail_call_of(RWST.__lift__)(liftIO(io))  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __state__(func: T.Any) -> RWST:  #62 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #62 (line in Coconut source)
                except _coconut.NameError: pass  #62 (line in Coconut source)
                try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #62 (line in Coconut source)
                except _coconut.NameError: pass  #62 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #62 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
                _coconut_match_check_0 = False  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #62 (line in Coconut source)
                    a = _coconut_sentinel  #62 (line in Coconut source)
                    s2 = _coconut_sentinel  #62 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #62 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_0[0]  #62 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_0[1]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    a = _coconut_match_set_name_a  #62 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #62 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #62 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __state__(func: T.Any) -> RWST = RWST((r, s) => pure(func(s) |> (def ((a, s2)) => (a, s2, mempty))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)
                if _coconut_match_check_0 is False:  #62 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __state__(func: T.Any) -> RWST = RWST((r, s) => pure(func(s) |> (def ((a, s2)) => (a, s2, mempty))))', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)
                return (a, s2, mempty)  #62 (line in Coconut source)

            return _coconut_lambda_0  #62 (line in Coconut source)
        return RWST(lambda r, s: pure(((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, )))))(func(s))))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __reader__(func: T.Any) -> RWST:  #65 (line in Coconut source)
        return RWST(lambda r, s: pure((func(r), s, mempty)))  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> RWST:  #68 (line in Coconut source)
        return RWST(lambda r, s: pure((aw[0], s, aw[1])))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __local__(self, func: T.Any) -> RWST:  #70 (line in Coconut source)
        return _coconut_tail_call_of(local)(func, self)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __listen__(self) -> RWST:  #72 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __pass__(self) -> RWST:  #74 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(self)  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __controlT__(func: T.Any) -> RWST:  #77 (line in Coconut source)
        return RWST(lambda r, s: func(_coconut_complex_partial(runRWST, {1: r, 2: s}, 3, ())))  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any, T.Any])) -> Maybe[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #80 (line in Coconut source)


    def __repr__(self) -> str:  #82 (line in Coconut source)
        return "<RWST>"  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #82 (line in Coconut source)

_nullRWST: RWST = RWST(lambda r, s: pure((None, s, mempty)))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def asRWST(m: T.Any) -> RWST:  #88 (line in Coconut source)
    """
    asRWST :: RWST r w s m a -> RWST r w s m a
    -- resolves placeholders like pure(x) and lift(m) to RWST
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullRWST)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRWST)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _run(m: RWST, r: T.Any, s: T.Any, w: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #96 (line in Coconut source)
    while True:  #96 (line in Coconut source)
        _coconut_match_to_0 = m.action  #97 (line in Coconut source)
        _coconut_match_check_1 = False  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #97 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #97 (line in Coconut source)
            inner = _coconut_sentinel  #97 (line in Coconut source)
            cont = _coconut_sentinel  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #97 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #97 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_1[1]  #97 (line in Coconut source)
                _coconut_match_check_1 = True  #97 (line in Coconut source)
        if _coconut_match_check_1:  #97 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #97 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #97 (line in Coconut source)
        if _coconut_match_check_1:  #97 (line in Coconut source)
            try:  #98 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #98 (line in Coconut source)
            except _coconut.NameError:  #98 (line in Coconut source)
                _coconut_tre_check_0 = False  #98 (line in Coconut source)
            if _coconut_tre_check_0:  #98 (line in Coconut source)
                (m, r, s, w, conts,) = (asRWST(inner), r, s, w, (cont, conts),)  #98 (line in Coconut source)
                continue  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asRWST(inner), r, s, w, (cont, conts))  #98 (line in Coconut source)

        elif TYPE_CHECKING:  #98 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #98 (line in Coconut source)
            finally: pass  #98 (line in Coconut source)
        result = m.action(r, s)  #99 (line in Coconut source)
        if not conts:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
                    _coconut_match_check_2 = False  #101 (line in Coconut source)
                    if TYPE_CHECKING:  #101 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #101 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_sentinel  #101 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_sentinel  #101 (line in Coconut source)
                        a = _coconut_sentinel  #101 (line in Coconut source)
                        s2 = _coconut_sentinel  #101 (line in Coconut source)
                        w2 = _coconut_sentinel  #101 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #101 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #101 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #101 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_temp_2[1]  #101 (line in Coconut source)
                            _coconut_match_set_name_w2 = _coconut_match_temp_2[2]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_2 = True  #101 (line in Coconut source)
                    if _coconut_match_check_2:  #101 (line in Coconut source)
                        a = _coconut_match_set_name_a  #101 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #101 (line in Coconut source)
                        w2 = _coconut_match_set_name_w2  #101 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #101 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
                    if _coconut_match_check_2 is False:  #101 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
                    return (a, s2, mappend(w, w2))  #101 (line in Coconut source)

            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), result)  #101 (line in Coconut source)
        next_cont, rest = conts  #102 (line in Coconut source)
        _coconut_match_to_1 = result  #103 (line in Coconut source)
        _coconut_match_check_3 = False  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #103 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #103 (line in Coconut source)
            _coconut_match_set_name_new_w = _coconut_sentinel  #103 (line in Coconut source)
            a = _coconut_sentinel  #103 (line in Coconut source)
            new_s = _coconut_sentinel  #103 (line in Coconut source)
            new_w = _coconut_sentinel  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #103 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3):  #103 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_4[0]  #103 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_4[1]  #103 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_match_temp_4[2]  #103 (line in Coconut source)
                    _coconut_match_check_3 = True  #103 (line in Coconut source)
        if _coconut_match_check_3:  #103 (line in Coconut source)
            a = _coconut_match_set_name_a  #103 (line in Coconut source)
            new_s = _coconut_match_set_name_new_s  #103 (line in Coconut source)
            new_w = _coconut_match_set_name_new_w  #103 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #103 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s, new_w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
        if _coconut_match_check_3:  #103 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asRWST(next_cont(a)), r, new_s, mappend(w, new_w), rest)  #104 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #105 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
            _coconut_match_check_4 = False  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_s3 = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_w3 = _coconut_sentinel  #105 (line in Coconut source)
                a2 = _coconut_sentinel  #105 (line in Coconut source)
                s3 = _coconut_sentinel  #105 (line in Coconut source)
                w3 = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #105 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #105 (line in Coconut source)
                    _coconut_match_set_name_a2 = _coconut_match_temp_5[0]  #105 (line in Coconut source)
                    _coconut_match_set_name_s3 = _coconut_match_temp_5[1]  #105 (line in Coconut source)
                    _coconut_match_set_name_w3 = _coconut_match_temp_5[2]  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_4 = True  #105 (line in Coconut source)
            if _coconut_match_check_4:  #105 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #105 (line in Coconut source)
                s3 = _coconut_match_set_name_s3  #105 (line in Coconut source)
                w3 = _coconut_match_set_name_w3  #105 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #105 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)
            if _coconut_match_check_4 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest)  #105 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_2))  #105 (line in Coconut source)
        return None  #96 (line in Coconut source)


_coconut_recursive_func_0 = _run  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #96 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def runRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    runRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, s, w)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asRWST(m), r, s, mempty, ())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWST)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def evalRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    evalRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, w)
    """  #118 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #119 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
            _coconut_match_check_5 = False  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #119 (line in Coconut source)
                a = _coconut_sentinel  #119 (line in Coconut source)
                w = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #119 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #119 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_6[0]  #119 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_6[2]  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_5 = True  #119 (line in Coconut source)
            if _coconut_match_check_5:  #119 (line in Coconut source)
                a = _coconut_match_set_name_a  #119 (line in Coconut source)
                w = _coconut_match_set_name_w  #119 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
            if _coconut_match_check_5 is False:  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            return (a, w)  #119 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runRWST(m, r, s))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWST)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def execRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    execRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (s, w)
    """  #125 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            _coconut_match_check_6 = False  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #126 (line in Coconut source)
                s2 = _coconut_sentinel  #126 (line in Coconut source)
                w = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3):  #126 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_7[1]  #126 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_7[2]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_6 = True  #126 (line in Coconut source)
            if _coconut_match_check_6:  #126 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #126 (line in Coconut source)
                w = _coconut_match_set_name_w  #126 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            if _coconut_match_check_6 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            return (s2, w)  #126 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), runRWST(m, r, s))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWST)  #122 (line in Coconut source)


def rws(func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> RWST:  #129 (line in Coconut source)
    """
    rws :: (Monoid w, Monad m) => (r -> s -> (a, s, w)) -> RWST r w s m a
    """  #132 (line in Coconut source)
    return RWST(lambda r, s: pure(func(r, s)))  #133 (line in Coconut source)


# Reader operations:

#: ask :: (Monoid w, Monad m) => RWST r w s m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rws)  #129 (line in Coconut source)


ask: RWST = RWST(lambda r, s: pure((r, s, mempty)))  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #142 (line in Coconut source)

def asks(func: _coconut.typing.Callable[[_coconut_typevar_R_1], _coconut_typevar_A_1]) -> RWST[_coconut_typevar_R_1, T.Any, T.Any, T.Any, _coconut_typevar_A_1]:  #142 (line in Coconut source)
    """
    asks :: (Monoid w, Monad m) => (r -> a) -> RWST r w s m a
    """  #145 (line in Coconut source)
    return RWST(lambda r, s: pure((func(r), s, mempty)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #142 (line in Coconut source)


reader = asks  #149 (line in Coconut source)


def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #152 (line in Coconut source)
    """
    local :: (r -> r) -> RWST r w s m a -> RWST r w s m a
    """  #155 (line in Coconut source)
    return RWST(lambda r, s: runRWST(m, func(r), s))  #156 (line in Coconut source)


# Writer operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #152 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #162 (line in Coconut source)

def tell(w: _coconut_typevar_W_1) -> RWST[T.Any, _coconut_typevar_W_1, T.Any, T.Any, Unit]:  #162 (line in Coconut source)
    """
    tell :: Monad m => w -> RWST r w s m ()
    """  #165 (line in Coconut source)
    return RWST(lambda r, s: pure(((), s, w)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #162 (line in Coconut source)


def listen(m: T.Any) -> RWST:  #169 (line in Coconut source)
    """
    listen :: Monad m => RWST r w s m a -> RWST r w s m (a, w)
    """  #172 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #173 (line in Coconut source)
        else:  #173 (line in Coconut source)
            try: r = _coconut_lambda_locals_1['r'] if 'r' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #173 (line in Coconut source)
            except _coconut.NameError: pass  #173 (line in Coconut source)
            try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #173 (line in Coconut source)
            except _coconut.NameError: pass  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #173 (line in Coconut source)
        else:  #173 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #173 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
                _coconut_match_check_7 = False  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #173 (line in Coconut source)
                    a = _coconut_sentinel  #173 (line in Coconut source)
                    s2 = _coconut_sentinel  #173 (line in Coconut source)
                    w = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3):  #173 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_8[1]  #173 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_8[2]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_7 = True  #173 (line in Coconut source)
                if _coconut_match_check_7:  #173 (line in Coconut source)
                    a = _coconut_match_set_name_a  #173 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #173 (line in Coconut source)
                    w = _coconut_match_set_name_w  #173 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #173 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
                if _coconut_match_check_7 is False:  #173 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)
                return ((a, w), s2, w)  #173 (line in Coconut source)

        return _coconut_lambda_5  #173 (line in Coconut source)
    return RWST(lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, ))))), runRWST(m, r, s)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #169 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_W_2])) -> RWST[T.Any, _coconut_typevar_W_2, T.Any, T.Any, _coconut_typevar_A_2]:  #176 (line in Coconut source)
    """
    writer :: Monad m => (a, w) -> RWST r w s m a
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(RWST.__writer__)(aw)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #176 (line in Coconut source)


def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #183 (line in Coconut source)
    """
    listens :: Monad m => (w -> b) -> RWST r w s m a -> RWST r w s m (a, b)
    """  #186 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #187 (line in Coconut source)
        else:  #187 (line in Coconut source)
            try: r = _coconut_lambda_locals_2['r'] if 'r' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
            try: s = _coconut_lambda_locals_2['s'] if 's' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #187 (line in Coconut source)
            except _coconut.NameError: pass  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(((a, func(w)), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #187 (line in Coconut source)
        else:  #187 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #187 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
                _coconut_match_check_8 = False  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #187 (line in Coconut source)
                    a = _coconut_sentinel  #187 (line in Coconut source)
                    s2 = _coconut_sentinel  #187 (line in Coconut source)
                    w = _coconut_sentinel  #187 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 3):  #187 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_9[1]  #187 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_9[2]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_8 = True  #187 (line in Coconut source)
                if _coconut_match_check_8:  #187 (line in Coconut source)
                    a = _coconut_match_set_name_a  #187 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #187 (line in Coconut source)
                    w = _coconut_match_set_name_w  #187 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #187 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => ((a, func(w)), s2, w)), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
                if _coconut_match_check_8 is False:  #187 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => ((a, func(w)), s2, w)), runRWST(m, r, s)))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                return ((a, func(w)), s2, w)  #187 (line in Coconut source)

        return _coconut_lambda_6  #187 (line in Coconut source)
    return RWST(lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, func(w)), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, ))))), runRWST(m, r, s)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #183 (line in Coconut source)


def pass_(m: T.Any) -> RWST:  #190 (line in Coconut source)
    """
    pass :: Monad m => RWST r w s m (a, w -> w) -> RWST r w s m a
    """  #193 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #194 (line in Coconut source)
        else:  #194 (line in Coconut source)
            try: r = _coconut_lambda_locals_3['r'] if 'r' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #194 (line in Coconut source)
            except _coconut.NameError: pass  #194 (line in Coconut source)
            try: s = _coconut_lambda_locals_3['s'] if 's' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #194 (line in Coconut source)
            except _coconut.NameError: pass  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [_coconut_lambda_arg_0_0, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #194 (line in Coconut source)
        else:  #194 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #194 (line in Coconut source)
            def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
                _coconut_match_check_9 = False  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #194 (line in Coconut source)
                    a = _coconut_sentinel  #194 (line in Coconut source)
                    func = _coconut_sentinel  #194 (line in Coconut source)
                    s2 = _coconut_sentinel  #194 (line in Coconut source)
                    w = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
                if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #194 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 3):  #194 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #194 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_10[1]  #194 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_10[2]  #194 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #194 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_11[0]  #194 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_11[1]  #194 (line in Coconut source)
                            if not _coconut_match_kwargs:  #194 (line in Coconut source)
                                _coconut_match_check_9 = True  #194 (line in Coconut source)
                if _coconut_match_check_9:  #194 (line in Coconut source)
                    a = _coconut_match_set_name_a  #194 (line in Coconut source)
                    func = _coconut_match_set_name_func  #194 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #194 (line in Coconut source)
                    w = _coconut_match_set_name_w  #194 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #194 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def (((a, func), s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
                if _coconut_match_check_9 is False:  #194 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def (((a, func), s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
                return (a, s2, func(w))  #194 (line in Coconut source)

        return _coconut_lambda_7  #194 (line in Coconut source)
    return RWST(lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [_coconut_lambda_arg_0_0, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, ))))), runRWST(m, r, s)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #190 (line in Coconut source)


def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #197 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> RWST r w s m a -> RWST r w s m a
    """  #200 (line in Coconut source)
    def _coconut_lambda_builder_4(_coconut_lambda_locals_4, _coconut_lambda_refs_4):  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #201 (line in Coconut source)
        else:  #201 (line in Coconut source)
            try: r = _coconut_lambda_locals_4['r'] if 'r' in _coconut_lambda_locals_4 else _coconut_lambda_refs_4()[0]()  #201 (line in Coconut source)
            except _coconut.NameError: pass  #201 (line in Coconut source)
            try: s = _coconut_lambda_locals_4['s'] if 's' in _coconut_lambda_locals_4 else _coconut_lambda_refs_4()[1]()  #201 (line in Coconut source)
            except _coconut.NameError: pass  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #201 (line in Coconut source)
        else:  #201 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #201 (line in Coconut source)
            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
                _coconut_match_check_10 = False  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #201 (line in Coconut source)
                    a = _coconut_sentinel  #201 (line in Coconut source)
                    s2 = _coconut_sentinel  #201 (line in Coconut source)
                    w = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
                if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 3):  #201 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_12[0]  #201 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_temp_12[1]  #201 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_12[2]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_10 = True  #201 (line in Coconut source)
                if _coconut_match_check_10:  #201 (line in Coconut source)
                    a = _coconut_match_set_name_a  #201 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #201 (line in Coconut source)
                    w = _coconut_match_set_name_w  #201 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #201 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
                if _coconut_match_check_10 is False:  #201 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)
                return (a, s2, func(w))  #201 (line in Coconut source)

        return _coconut_lambda_8  #201 (line in Coconut source)
    return RWST(lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_4(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, ))))), runRWST(m, r, s)))  #201 (line in Coconut source)


# State operations:

#: get :: (Monoid w, Monad m) => RWST r w s m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #197 (line in Coconut source)


get: RWST = RWST(lambda r, s: pure((s, s, mempty)))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #210 (line in Coconut source)

def put(s: _coconut_typevar_S_1) -> RWST[T.Any, T.Any, _coconut_typevar_S_1, T.Any, Unit]:  #210 (line in Coconut source)
    """
    put :: (Monoid w, Monad m) => s -> RWST r w s m ()
    """  #213 (line in Coconut source)
    return RWST(lambda r, _: pure(((), s, mempty)))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #210 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #217 (line in Coconut source)

def modify(func: _coconut.typing.Callable[[_coconut_typevar_S_2], _coconut_typevar_S_2]) -> RWST[T.Any, T.Any, _coconut_typevar_S_2, T.Any, Unit]:  #217 (line in Coconut source)
    """
    modify :: (Monoid w, Monad m) => (s -> s) -> RWST r w s m ()
    """  #220 (line in Coconut source)
    return RWST(lambda r, s: pure(((), func(s), mempty)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #217 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #224 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_A_3]) -> RWST[T.Any, T.Any, _coconut_typevar_S_3, T.Any, _coconut_typevar_A_3]:  #224 (line in Coconut source)
    """
    gets :: (Monoid w, Monad m) => (s -> a) -> RWST r w s m a
    """  #227 (line in Coconut source)
    return RWST(lambda r, s: pure((func(s), s, mempty)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #224 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #231 (line in Coconut source)

def state(func: _coconut.typing.Callable[[_coconut_typevar_S_4], (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_S_4])]) -> RWST[T.Any, T.Any, _coconut_typevar_S_4, T.Any, _coconut_typevar_A_4]:  #231 (line in Coconut source)
    """
    state :: (Monoid w, Monad m) => (s -> (a, s)) -> RWST r w s m a
    """  #234 (line in Coconut source)
    def _coconut_lambda_builder_5(_coconut_lambda_locals_5, _coconut_lambda_refs_5):  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #235 (line in Coconut source)
        else:  #235 (line in Coconut source)
            try: r = _coconut_lambda_locals_5['r'] if 'r' in _coconut_lambda_locals_5 else _coconut_lambda_refs_5()[0]()  #235 (line in Coconut source)
            except _coconut.NameError: pass  #235 (line in Coconut source)
            try: s = _coconut_lambda_locals_5['s'] if 's' in _coconut_lambda_locals_5 else _coconut_lambda_refs_5()[1]()  #235 (line in Coconut source)
            except _coconut.NameError: pass  #235 (line in Coconut source)
        @_coconut_tco  #235 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #235 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
            _coconut_match_check_11 = False  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #235 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #235 (line in Coconut source)
                a = _coconut_sentinel  #235 (line in Coconut source)
                s2 = _coconut_sentinel  #235 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #235 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #235 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13[0]  #235 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_13[1]  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_11 = True  #235 (line in Coconut source)
            if _coconut_match_check_11:  #235 (line in Coconut source)
                a = _coconut_match_set_name_a  #235 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #235 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #235 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #235 (line in Coconut source)
            if _coconut_match_check_11 is False:  #235 (line in Coconut source)
                raise _coconut_FunctionMatchError('RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)
            return _coconut_tail_call_of(pure)((a, s2, mempty))  #235 (line in Coconut source)

        return _coconut_lambda_9  #235 (line in Coconut source)
    return RWST(lambda r, s: (((_coconut_lambda_builder_5(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, )))))(func(s))))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #231 (line in Coconut source)


def rwsT(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> RWST:  #238 (line in Coconut source)
    """
    rwsT :: Functor m => (r -> s -> m (a, s, w)) -> RWST r w s m a
    """  #241 (line in Coconut source)
    return RWST(func)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rwsT)  #238 (line in Coconut source)


def mapRWST(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #245 (line in Coconut source)
    """
    mapRWST :: (m (a, s, w) -> n (b, s, w')) -> RWST r w s m a -> RWST r w' s n b
    """  #248 (line in Coconut source)
    return RWST(lambda r, s: func(runRWST(m, r, s)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRWST)  #245 (line in Coconut source)


def withRWST(func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> RWST:  #252 (line in Coconut source)
    """
    withRWST :: (r' -> s -> (r, s)) -> RWST r w s m a -> RWST r' w s m a
    """  #255 (line in Coconut source)
    return RWST(lambda r, s: runRWST(m, *func(r, s)))  #256 (line in Coconut source)


# RWS r w s = RWST r w s Identity:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRWST)  #252 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #261 (line in Coconut source)
if TYPE_CHECKING:  #261 (line in Coconut source)
    RWS = _coconut.TypeAliasType("RWS", 'RWST[_coconut_typevar_R_2, _coconut_typevar_W_3, _coconut_typevar_S_5, Identity, _coconut_typevar_A_5]', type_params=(_coconut_typevar_R_2, _coconut_typevar_W_3, _coconut_typevar_S_5, _coconut_typevar_A_5,))  # type: _coconut.typing.TypeAlias  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    RWS = _coconut_type_alias('RWS', 'RWST[_coconut_typevar_R_2, _coconut_typevar_W_3, _coconut_typevar_S_5, Identity, _coconut_typevar_A_5]', _coconut.globals(), None, None, (_coconut_typevar_R_2, _coconut_typevar_W_3, _coconut_typevar_S_5, _coconut_typevar_A_5,))  #261 (line in Coconut source)



@_coconut_tco  #264 (line in Coconut source)
def runRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #264 (line in Coconut source)
    """
    runRWS :: Monoid w => RWS r w s a -> r -> s -> (a, s, w)
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runRWST(m, r, s))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWS)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def evalRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #271 (line in Coconut source)
    """
    evalRWS :: Monoid w => RWS r w s a -> r -> s -> (a, w)
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(evalRWST(m, r, s))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWS)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def execRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #278 (line in Coconut source)
    """
    execRWS :: Monoid w => RWS r w s a -> r -> s -> (s, w)
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(execRWST(m, r, s))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWS)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def mapRWS(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any, T.Any])], m: T.Any) -> RWST:  #285 (line in Coconut source)
    """
    mapRWS :: ((a, s, w) -> (b, s, w')) -> RWS r w s a -> RWS r w' s b
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(mapRWST)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRWS)  #285 (line in Coconut source)


withRWS = withRWST  #292 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (RWST m) a b
#: -- where a' is what the inner monad returns for an a
#: --  (escaping goes back to the state that callCC was called in)
liftCallCC = _coconut_partial(_lift_callCC_reset, RWST)  #300 (line in Coconut source)

#: liftCallCC' :: CallCC m a' b' -> CallCC (RWST m) a b
#: -- like liftCallCC, but escaping keeps the current state
liftCallCC_ = _coconut_partial(_lift_callCC, RWST)  #304 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (RWST m) a
liftCatch = _coconut_partial(_lift_catch, RWST)  #307 (line in Coconut source)


__all__ = [  #310 (line in Coconut source)
    "RWST",  #311 (line in Coconut source)
    "asRWST",  #312 (line in Coconut source)
    "runRWST",  #313 (line in Coconut source)
    "evalRWST",  #314 (line in Coconut source)
    "execRWST",  #315 (line in Coconut source)
    "rws",  #316 (line in Coconut source)
    "ask",  #317 (line in Coconut source)
    "asks",  #318 (line in Coconut source)
    "local",  #319 (line in Coconut source)
    "tell",  #320 (line in Coconut source)
    "listen",  #321 (line in Coconut source)
    "censor",  #322 (line in Coconut source)
    "get",  #323 (line in Coconut source)
    "put",  #324 (line in Coconut source)
    "modify",  #325 (line in Coconut source)
    "gets",  #326 (line in Coconut source)
    "state",  #327 (line in Coconut source)
    "reader",  #328 (line in Coconut source)
    "writer",  #329 (line in Coconut source)
    "listens",  #330 (line in Coconut source)
    "pass_",  #331 (line in Coconut source)
    "mapRWST",  #332 (line in Coconut source)
    "withRWST",  #333 (line in Coconut source)
    "rwsT",  #334 (line in Coconut source)
    "RWS",  #335 (line in Coconut source)
    "runRWS",  #336 (line in Coconut source)
    "evalRWS",  #337 (line in Coconut source)
    "execRWS",  #338 (line in Coconut source)
    "mapRWS",  #339 (line in Coconut source)
    "withRWS",  #340 (line in Coconut source)
    "liftCallCC",  #341 (line in Coconut source)
    "liftCallCC_",  #342 (line in Coconut source)
    "liftCatch"]  #343 (line in Coconut source)
