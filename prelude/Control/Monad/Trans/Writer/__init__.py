#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d4da9fe

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Writer: the WriterT monad transformer, which adds an
accumulated Monoid output to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.base.trampoline import Bind  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #12 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_WriterT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('action',)  #15 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'WriterT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def action(self) -> 'T.Any':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_WriterT(_coconut.typing.NamedTuple("WriterT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class WriterT(_coconut_data_fields_WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    newtype WriterT w m a = WriterT {runWriterT :: m (a, w)}
    -- WriterT(m) wraps an inner monadic (result, output) pair; binds are
    --  run by a loop, so long chains of binds run in constant stack space
    --  when the inner monad is pure or stack-safe itself
    """  #21 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('action',)  #15 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        action: T.Any  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> WriterT[T.Any, T.Any, _coconut_typevar_B_0]:  #23 (line in Coconut source)
        return WriterT(pure((x, mempty)))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #25 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: WriterT(pure((func(a), mempty))))  #25 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #27 (line in Coconut source)
        return WriterT(Bind(self, func))  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    def __fail__(msg: str) -> WriterT:  #30 (line in Coconut source)
        from prelude.base.classes import fail  #31 (line in Coconut source)
        return WriterT(fail(msg))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterT:  #35 (line in Coconut source)
        return WriterT(fmap(lambda a: (a, mempty), m))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterT:  #38 (line in Coconut source)
        return _coconut_tail_call_of(WriterT.__lift__)(liftIO(io))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterT:  #41 (line in Coconut source)
        return WriterT(pure(aw))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __listen__(self) -> WriterT:  #43 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __pass__(self) -> WriterT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(self)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __controlT__(func: T.Any) -> WriterT:  #48 (line in Coconut source)
        return WriterT(func(runWriterT))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #51 (line in Coconut source)


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return "<WriterT>"  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #53 (line in Coconut source)

_nullWriterT: WriterT = WriterT(pure((None, mempty)))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def asWriterT(m: T.Any) -> WriterT:  #59 (line in Coconut source)
    """
    asWriterT :: WriterT w m a -> WriterT w m a
    -- resolves placeholders like pure(x) and lift(m) to WriterT
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterT)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterT)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _run(m: WriterT, acc: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #67 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        _coconut_match_to_0 = m.action  #68 (line in Coconut source)
        _coconut_match_check_0 = False  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #68 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #68 (line in Coconut source)
            inner = _coconut_sentinel  #68 (line in Coconut source)
            cont = _coconut_sentinel  #68 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #68 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #68 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #68 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #68 (line in Coconut source)
                _coconut_match_check_0 = True  #68 (line in Coconut source)
        if _coconut_match_check_0:  #68 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #68 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #68 (line in Coconut source)
        if _coconut_match_check_0:  #68 (line in Coconut source)
            try:  #69 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #69 (line in Coconut source)
            except _coconut.NameError:  #69 (line in Coconut source)
                _coconut_tre_check_0 = False  #69 (line in Coconut source)
            if _coconut_tre_check_0:  #69 (line in Coconut source)
                (m, acc, conts,) = (asWriterT(inner), acc, (cont, conts),)  #69 (line in Coconut source)
                continue  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asWriterT(inner), acc, (cont, conts))  #69 (line in Coconut source)

        elif TYPE_CHECKING:  #69 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #69 (line in Coconut source)
            finally: pass  #69 (line in Coconut source)
        result = m.action  #70 (line in Coconut source)
        if not conts:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
                    _coconut_match_check_1 = False  #72 (line in Coconut source)
                    if TYPE_CHECKING:  #72 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #72 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_sentinel  #72 (line in Coconut source)
                        a = _coconut_sentinel  #72 (line in Coconut source)
                        w = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #72 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #72 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_1[1]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_1 = True  #72 (line in Coconut source)
                    if _coconut_match_check_1:  #72 (line in Coconut source)
                        a = _coconut_match_set_name_a  #72 (line in Coconut source)
                        w = _coconut_match_set_name_w  #72 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #72 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, w)) => (a, mappend(acc, w))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #72 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return fmap((def ((a, w)) => (a, mappend(acc, w))), result)', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                    return (a, mappend(acc, w))  #72 (line in Coconut source)

            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #72 (line in Coconut source)
        next_cont, rest = conts  #73 (line in Coconut source)
        _coconut_match_to_1 = result  #74 (line in Coconut source)
        _coconut_match_check_2 = False  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #74 (line in Coconut source)
            a = _coconut_sentinel  #74 (line in Coconut source)
            w = _coconut_sentinel  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #74 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #74 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_3[1]  #74 (line in Coconut source)
                    _coconut_match_check_2 = True  #74 (line in Coconut source)
        if _coconut_match_check_2:  #74 (line in Coconut source)
            a = _coconut_match_set_name_a  #74 (line in Coconut source)
            w = _coconut_match_set_name_w  #74 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #74 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_match_check_2:  #74 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a)), mappend(acc, w), rest)  #75 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #76 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
            _coconut_match_check_3 = False  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut_sentinel  #76 (line in Coconut source)
                a2 = _coconut_sentinel  #76 (line in Coconut source)
                w2 = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #76 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #76 (line in Coconut source)
                    _coconut_match_set_name_a2 = _coconut_match_temp_4[0]  #76 (line in Coconut source)
                    _coconut_match_set_name_w2 = _coconut_match_temp_4[1]  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_3 = True  #76 (line in Coconut source)
            if _coconut_match_check_3:  #76 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #76 (line in Coconut source)
                w2 = _coconut_match_set_name_w2  #76 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
            if _coconut_match_check_3 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a2)), mappend(acc, w2), rest)  #76 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_1))  #76 (line in Coconut source)
        return None  #67 (line in Coconut source)


_coconut_recursive_func_0 = _run  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #67 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def runWriterT(m: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    runWriterT :: WriterT w m a -> m (a, w)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asWriterT(m), mempty, ())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterT)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def execWriterT(m: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    execWriterT :: Monad m => WriterT w m a -> m w
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runWriterT(m))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterT)  #86 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #93 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1])) -> WriterT[_coconut_typevar_W_1, T.Any, _coconut_typevar_A_1]:  #93 (line in Coconut source)
    """
    writer :: Monad m => (a, w) -> WriterT w m a
    """  #96 (line in Coconut source)
    return WriterT(pure(aw))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #93 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #100 (line in Coconut source)

def tell(w: _coconut_typevar_W_2) -> WriterT[_coconut_typevar_W_2, T.Any, Unit]:  #100 (line in Coconut source)
    """
    tell :: Monad m => w -> WriterT w m ()
    """  #103 (line in Coconut source)
    return WriterT(pure(((), w)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #100 (line in Coconut source)


def listen(m: T.Any) -> WriterT:  #107 (line in Coconut source)
    """
    listen :: Monad m => WriterT w m a -> WriterT w m (a, w)
    """  #110 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
            _coconut_match_check_4 = False  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #111 (line in Coconut source)
                a = _coconut_sentinel  #111 (line in Coconut source)
                w = _coconut_sentinel  #111 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #111 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #111 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5[0]  #111 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_5[1]  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                a = _coconut_match_set_name_a  #111 (line in Coconut source)
                w = _coconut_match_set_name_w  #111 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #111 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
            if _coconut_match_check_4 is False:  #111 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
            return ((a, w), w)  #111 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runWriterT(m)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #107 (line in Coconut source)


def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #114 (line in Coconut source)
    """
    listens :: Monad m => (w -> b) -> WriterT w m a -> WriterT w m (a, b)
    """  #117 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((a, func(w)), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
            _coconut_match_check_5 = False  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #118 (line in Coconut source)
                a = _coconut_sentinel  #118 (line in Coconut source)
                w = _coconut_sentinel  #118 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #118 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #118 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_6[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_6[1]  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_5 = True  #118 (line in Coconut source)
            if _coconut_match_check_5:  #118 (line in Coconut source)
                a = _coconut_match_set_name_a  #118 (line in Coconut source)
                w = _coconut_match_set_name_w  #118 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => ((a, func(w)), w)), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
            if _coconut_match_check_5 is False:  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => ((a, func(w)), w)), runWriterT(m)))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            return ((a, func(w)), w)  #118 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([(((a, func(w)), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runWriterT(m)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #114 (line in Coconut source)


def pass_(m: T.Any) -> WriterT:  #121 (line in Coconut source)
    """
    pass :: Monad m => WriterT w m (a, w -> w) -> WriterT w m a
    -- m returns a result and a function, which is applied to m's output
    """  #125 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            _coconut_match_check_6 = False  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #126 (line in Coconut source)
                a = _coconut_sentinel  #126 (line in Coconut source)
                func = _coconut_sentinel  #126 (line in Coconut source)
                w = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #126 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_7[1]  #126 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #126 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_6 = True  #126 (line in Coconut source)
            if _coconut_match_check_6:  #126 (line in Coconut source)
                a = _coconut_match_set_name_a  #126 (line in Coconut source)
                func = _coconut_match_set_name_func  #126 (line in Coconut source)
                w = _coconut_match_set_name_w  #126 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def (((a, func), w)) => (a, func(w))), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            if _coconut_match_check_6 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def (((a, func), w)) => (a, func(w))), runWriterT(m)))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            return (a, func(w))  #126 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), runWriterT(m)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #121 (line in Coconut source)


def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #129 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> WriterT w m a -> WriterT w m a
    """  #132 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #133 (line in Coconut source)
    else:  #133 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #133 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
            _coconut_match_check_7 = False  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #133 (line in Coconut source)
                a = _coconut_sentinel  #133 (line in Coconut source)
                w = _coconut_sentinel  #133 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #133 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #133 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_9[1]  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_7 = True  #133 (line in Coconut source)
            if _coconut_match_check_7:  #133 (line in Coconut source)
                a = _coconut_match_set_name_a  #133 (line in Coconut source)
                w = _coconut_match_set_name_w  #133 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #133 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)
            if _coconut_match_check_7 is False:  #133 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
            return (a, func(w))  #133 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), runWriterT(m)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #129 (line in Coconut source)


def mapWriterT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #136 (line in Coconut source)
    """
    mapWriterT :: (m (a, w) -> n (b, w')) -> WriterT w m a -> WriterT w' n b
    """  #139 (line in Coconut source)
    return WriterT(func(runWriterT(m)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriterT)  #136 (line in Coconut source)


def writerT(m: T.Any) -> WriterT:  #143 (line in Coconut source)
    """
    writerT :: Functor m => m (a, w) -> WriterT w m a
    """  #146 (line in Coconut source)
    return WriterT(m)  #147 (line in Coconut source)


# Writer w = WriterT w Identity (Control.Monad.Writer has a faster Writer type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerT)  #143 (line in Coconut source)


Writer = WriterT  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def runWriter(m: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #155 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runWriterT(m))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #155 (line in Coconut source)


def execWriter(m: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #165 (line in Coconut source)
    return runWriter(m)[1]  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> WriterT:  #169 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(mapWriterT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #173 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (WriterT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #169 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, WriterT)  #180 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (WriterT m) a
liftCatch = _coconut_partial(_lift_catch, WriterT)  #183 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "WriterT",  #187 (line in Coconut source)
    "asWriterT",  #188 (line in Coconut source)
    "runWriterT",  #189 (line in Coconut source)
    "execWriterT",  #190 (line in Coconut source)
    "writer",  #191 (line in Coconut source)
    "tell",  #192 (line in Coconut source)
    "listen",  #193 (line in Coconut source)
    "censor",  #194 (line in Coconut source)
    "mapWriterT",  #195 (line in Coconut source)
    "listens",  #196 (line in Coconut source)
    "pass_",  #197 (line in Coconut source)
    "writerT",  #198 (line in Coconut source)
    "Writer",  #199 (line in Coconut source)
    "runWriter",  #200 (line in Coconut source)
    "execWriter",  #201 (line in Coconut source)
    "mapWriter",  #202 (line in Coconut source)
    "liftCallCC",  #203 (line in Coconut source)
    "liftCatch"]  #204 (line in Coconut source)
