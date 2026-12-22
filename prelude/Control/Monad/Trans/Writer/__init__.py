#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27c773fe

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Writer: the WriterT monad transformer, which adds an
accumulated Monoid output to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class WriterT(_coconut.collections.namedtuple("WriterT", ('action',)), Monadic[T.Any]):  #12 (line in Coconut source)
    """
    newtype WriterT w m a = WriterT {runWriterT :: m (a, w)}
    -- WriterT(m) wraps an inner monadic (result, output) pair; binds are
    --  run by a loop, so long chains of binds run in constant stack space
    --  when the inner monad is pure or stack-safe itself
    """  #18 (line in Coconut source)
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
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    @staticmethod  #19 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    def __pure__(x: T.Any) -> WriterT:  #20 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(pure((x, mempty)))  #20 (line in Coconut source)


    @_coconut_tco  #22 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WriterT:  #22 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: WriterT(pure((func(a), mempty))))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __bind__(self, func: T.Any) -> WriterT:  #24 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(Bind(self, func))  #24 (line in Coconut source)


    @staticmethod  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __fail__(msg: str) -> WriterT:  #27 (line in Coconut source)
        from prelude.base.classes import fail  #28 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(fail(msg))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterT:  #32 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(fmap(lambda a: (a, mempty), m))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterT:  #35 (line in Coconut source)
        return _coconut_tail_call_of(WriterT.__lift__)(liftIO(io))  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> WriterT:  #37 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #38 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(catchError(runWriterT(self), lambda e: runWriterT(handler(e))))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterT:  #42 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(pure(aw))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __listen__(self) -> WriterT:  #44 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __pass__(self) -> WriterT:  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, f(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
        else:  #46 (line in Coconut source)
            @_coconut_mark_as_match  #46 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
                _coconut_match_check_0 = False  #46 (line in Coconut source)
                _coconut_match_temp_0 = False  #46 (line in Coconut source)
                _coconut_match_temp_1 = False  #46 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    a = _coconut_sentinel  #46 (line in Coconut source)
                    f = _coconut_sentinel  #46 (line in Coconut source)
                    w = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #46 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
                if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #46 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #46 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_2[1]  #46 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #46 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #46 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_3[1]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #46 (line in Coconut source)
                        a = _coconut_match_set_name_a  #46 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #46 (line in Coconut source)
                        f = _coconut_match_set_name_f  #46 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #46 (line in Coconut source)
                        w = _coconut_match_set_name_w  #46 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0 or _coconut_match_temp_1):  #46 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __pass__(self) -> WriterT = WriterT(fmap((def (((a, f), w)) => (a, f(w))), runWriterT(self)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
                if _coconut_match_check_0 is False:  #46 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __pass__(self) -> WriterT = WriterT(fmap((def (((a, f), w)) => (a, f(w))), runWriterT(self)))', _coconut_match_args)  #46 (line in Coconut source)
                return (a, f(w))  #46 (line in Coconut source)

        return _coconut_tail_call_of(WriterT)(fmap((((lambda _coconut_lambda_arg_0: ([((a, f(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), runWriterT(self)))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __local__(self, func: T.Any) -> WriterT:  #48 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #49 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(local(func, runWriterT(self)))  #50 (line in Coconut source)


    def __repr__(self) -> str:  #52 (line in Coconut source)
        return "<WriterT>"  #52 (line in Coconut source)



_nullWriterT: WriterT = WriterT(pure((None, mempty)))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def asWriterT(m: T.Any) -> WriterT:  #58 (line in Coconut source)
    """
    asWriterT :: WriterT w m a -> WriterT w m a
    -- resolves placeholders like pure(x) and lift(m) to WriterT
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullWriterT)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterT)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _run(m: WriterT, acc: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #66 (line in Coconut source)
    while True:  #66 (line in Coconut source)
        _coconut_match_to_0 = m.action  #67 (line in Coconut source)
        _coconut_match_check_1 = False  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_temp_4 = False  # type: _coconut.bool  #67 (line in Coconut source)
            inner = _coconut_sentinel  #67 (line in Coconut source)
            cont = _coconut_sentinel  #67 (line in Coconut source)
        _coconut_match_temp_5 = Bind  #67 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_5)):  #67 (line in Coconut source)
            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #67 (line in Coconut source)
            _coconut_match_check_1 = True  #67 (line in Coconut source)
        if _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_check_1 = False  #67 (line in Coconut source)
            if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #67 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_temp_6:  #67 (line in Coconut source)
                    if TYPE_CHECKING:  #67 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_to_0  #67 (line in Coconut source)
                    else:  #67 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #67 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_7) >= 2:  #67 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_7[0]  #67 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_7[1]  #67 (line in Coconut source)
                        _coconut_match_temp_8 = (_coconut.len(_coconut_match_temp_7) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_7) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_7[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_7) == 2  #67 (line in Coconut source)
                        if _coconut_match_temp_8:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
                if _coconut_match_check_1:  #67 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #67 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #67 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #67 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #67 (line in Coconut source)

            if not _coconut_match_check_1:  #67 (line in Coconut source)
                if not _coconut_match_temp_6:  #67 (line in Coconut source)
                    if TYPE_CHECKING:  #67 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_0, Bind)  #67 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(Bind, _coconut_match_to_0)  #67 (line in Coconut source)
                    else:  #67 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(Bind, _coconut_match_to_0)  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
                if _coconut_match_check_1:  #67 (line in Coconut source)
                    _coconut_match_check_1 = False  #67 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                        if _coconut_match_temp_4:  #67 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)

                    if not _coconut_match_check_1:  #67 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #67 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #67 (line in Coconut source)
                        if not _coconut_match_temp_4:  #67 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #67 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_9) is not _coconut.tuple:  #67 (line in Coconut source)
                                raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #67 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_9) < 2:  #67 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_9),))  #67 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_9[0], _coconut_sentinel)  #67 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_9[1], _coconut_sentinel)  #67 (line in Coconut source)
                            if (_coconut_match_temp_10 is not _coconut_sentinel) and (_coconut_match_temp_11 is not _coconut_sentinel):  #67 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_10  #67 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_11  #67 (line in Coconut source)
                                _coconut_match_check_1 = True  #67 (line in Coconut source)
                        if _coconut_match_check_1:  #67 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #67 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #67 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #67 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #67 (line in Coconut source)




        if _coconut_match_check_1:  #67 (line in Coconut source)
            try:  #68 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #68 (line in Coconut source)
            except _coconut.NameError:  #68 (line in Coconut source)
                _coconut_tre_check_0 = False  #68 (line in Coconut source)
            if _coconut_tre_check_0:  #68 (line in Coconut source)
                (m, acc, conts,) = (asWriterT(inner), acc, (cont, conts),)  #68 (line in Coconut source)
                continue  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asWriterT(inner), acc, (cont, conts))  #68 (line in Coconut source)

        result = m.action  #69 (line in Coconut source)
        if not conts:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                @_coconut_mark_as_match  #71 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
                    _coconut_match_check_2 = False  #71 (line in Coconut source)
                    _coconut_match_temp_12 = False  #71 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #71 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #71 (line in Coconut source)
                    if TYPE_CHECKING:  #71 (line in Coconut source)
                        a = _coconut_sentinel  #71 (line in Coconut source)
                        w = _coconut_sentinel  #71 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #71 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #71 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #71 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #71 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #71 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #71 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_13[0]  #71 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_13[1]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_2 = True  #71 (line in Coconut source)
                    if _coconut_match_check_2:  #71 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #71 (line in Coconut source)
                            a = _coconut_match_set_name_a  #71 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #71 (line in Coconut source)
                            w = _coconut_match_set_name_w  #71 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_12):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, w)) => (a, mappend(acc, w))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)
                    if _coconut_match_check_2 is False:  #71 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return fmap((def ((a, w)) => (a, mappend(acc, w))), result)', _coconut_match_args)  #71 (line in Coconut source)
                    return (a, mappend(acc, w))  #71 (line in Coconut source)

            return fmap((((lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), result)  #71 (line in Coconut source)
        next_cont, rest = conts  #72 (line in Coconut source)
        _coconut_match_to_1 = result  #73 (line in Coconut source)
        _coconut_match_check_3 = False  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_14 = False  # type: _coconut.bool  #73 (line in Coconut source)
            a = _coconut_sentinel  #73 (line in Coconut source)
            w = _coconut_sentinel  #73 (line in Coconut source)
        _coconut_match_temp_15 = Pure  #73 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_15)):  #73 (line in Coconut source)
            _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #73 (line in Coconut source)
            _coconut_match_check_3 = True  #73 (line in Coconut source)
        _coconut_match_temp_17 = False  #73 (line in Coconut source)
        _coconut_match_temp_18 = False  #73 (line in Coconut source)
        if _coconut_match_check_3:  #73 (line in Coconut source)
            _coconut_match_check_3 = False  #73 (line in Coconut source)
            if not _coconut_match_check_3 and not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_temp_19 = False  #73 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_temp_16:  #73 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_to_1  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_tuple_getitem(_coconut_match_temp_20, _coconut_all_fields)  #73 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_21) >= 1:  #73 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #73 (line in Coconut source)
                        _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_21) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_21) <= _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_20, "_coconut_data_defaults", {}) and _coconut_match_temp_21[i] == _coconut.getattr(_coconut_match_temp_20, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_20, "__match_args__") else _coconut.len(_coconut_match_temp_21) == 1  #73 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2) and (_coconut_match_temp_23):  #73 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #73 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_22[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_22[1]  #73 (line in Coconut source)
                            _coconut_match_check_3 = True  #73 (line in Coconut source)
                if _coconut_match_check_3:  #73 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #73 (line in Coconut source)
                        a = _coconut_match_set_name_a  #73 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #73 (line in Coconut source)
                        w = _coconut_match_set_name_w  #73 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_19):  #73 (line in Coconut source)
                    _coconut_match_temp_17 = True  #73 (line in Coconut source)

            if not _coconut_match_check_3:  #73 (line in Coconut source)
                if not _coconut_match_temp_16:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #73 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_self_match(Pure, _coconut_match_to_1)  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_self_match(Pure, _coconut_match_to_1)  #73 (line in Coconut source)
                    _coconut_match_check_3 = True  #73 (line in Coconut source)
                _coconut_match_temp_24 = False  #73 (line in Coconut source)
                _coconut_match_temp_25 = False  #73 (line in Coconut source)
                if _coconut_match_check_3:  #73 (line in Coconut source)
                    _coconut_match_check_3 = False  #73 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_temp_26 = False  #73 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_sentinel  #73 (line in Coconut source)
                        if (_coconut_match_temp_14) and ((_coconut.isinstance(_coconut_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2):  #73 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #73 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_to_1[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_to_1[1]  #73 (line in Coconut source)
                            _coconut_match_check_3 = True  #73 (line in Coconut source)
                        if _coconut_match_check_3:  #73 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #73 (line in Coconut source)
                                a = _coconut_match_set_name_a  #73 (line in Coconut source)
                            if _coconut_match_set_name_w is not _coconut_sentinel:  #73 (line in Coconut source)
                                w = _coconut_match_set_name_w  #73 (line in Coconut source)
                        if _coconut_match_check_3 and (_coconut_match_temp_26):  #73 (line in Coconut source)
                            _coconut_match_temp_24 = True  #73 (line in Coconut source)

                    if not _coconut_match_check_3:  #73 (line in Coconut source)
                        _coconut_match_temp_27 = False  #73 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_sentinel  #73 (line in Coconut source)
                        if not _coconut_match_temp_14:  #73 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #73 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_28) is not _coconut.tuple:  #73 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #73 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_28) < 1:  #73 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #73 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_28[0], _coconut_sentinel)  #73 (line in Coconut source)
                            if (_coconut_match_temp_29 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #73 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #73 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_29[0]  #73 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_29[1]  #73 (line in Coconut source)
                                _coconut_match_check_3 = True  #73 (line in Coconut source)
                        if _coconut_match_check_3:  #73 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #73 (line in Coconut source)
                                a = _coconut_match_set_name_a  #73 (line in Coconut source)
                            if _coconut_match_set_name_w is not _coconut_sentinel:  #73 (line in Coconut source)
                                w = _coconut_match_set_name_w  #73 (line in Coconut source)
                        if _coconut_match_check_3 and (_coconut_match_temp_27):  #73 (line in Coconut source)
                            _coconut_match_temp_25 = True  #73 (line in Coconut source)


                if _coconut_match_check_3 and (_coconut_match_temp_24 or _coconut_match_temp_25):  #73 (line in Coconut source)
                    _coconut_match_temp_18 = True  #73 (line in Coconut source)


        if _coconut_match_check_3 and (_coconut_match_temp_17 or _coconut_match_temp_18):  #73 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
        if _coconut_match_check_3:  #73 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a)), mappend(acc, w), rest)  #74 (line in Coconut source)
        @_coconut_tco  #75 (line in Coconut source)
        @_coconut_mark_as_match  #75 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
            _coconut_match_check_4 = False  #75 (line in Coconut source)
            _coconut_match_temp_30 = False  #75 (line in Coconut source)
            _coconut_match_set_name_a2 = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_match_set_name_w2 = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                a2 = _coconut_sentinel  #75 (line in Coconut source)
                w2 = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #75 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #75 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #75 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #75 (line in Coconut source)
                    _coconut_match_set_name_a2 = _coconut_match_temp_31[0]  #75 (line in Coconut source)
                    _coconut_match_set_name_w2 = _coconut_match_temp_31[1]  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_4 = True  #75 (line in Coconut source)
            if _coconut_match_check_4:  #75 (line in Coconut source)
                if _coconut_match_set_name_a2 is not _coconut_sentinel:  #75 (line in Coconut source)
                    a2 = _coconut_match_set_name_a2  #75 (line in Coconut source)
                if _coconut_match_set_name_w2 is not _coconut_sentinel:  #75 (line in Coconut source)
                    w2 = _coconut_match_set_name_w2  #75 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_30):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            if _coconut_match_check_4 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))', _coconut_match_args)  #75 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a2)), mappend(acc, w2), rest)  #75 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_2))  #75 (line in Coconut source)
        return None  #66 (line in Coconut source)


_coconut_recursive_func_0 = _run  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #66 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def runWriterT(m: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    runWriterT :: WriterT w m a -> m (a, w)
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asWriterT(m), mempty, ())  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterT)  #78 (line in Coconut source)


def execWriterT(m: T.Any) -> T.Any:  #85 (line in Coconut source)
    """
    execWriterT :: Monad m => WriterT w m a -> m w
    """  #88 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((1)), runWriterT(m))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterT)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterT:  #92 (line in Coconut source)
    """
    writer :: Monad m => (a, w) -> WriterT w m a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(WriterT)(pure(aw))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def tell(w: T.Any) -> WriterT:  #99 (line in Coconut source)
    """
    tell :: Monad m => w -> WriterT w m ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(WriterT)(pure(((), w)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def listen(m: T.Any) -> WriterT:  #106 (line in Coconut source)
    """
    listen :: Monad m => WriterT w m a -> WriterT w m (a, w)
    """  #109 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        @_coconut_mark_as_match  #110 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
            _coconut_match_check_5 = False  #110 (line in Coconut source)
            _coconut_match_temp_32 = False  #110 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #110 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                a = _coconut_sentinel  #110 (line in Coconut source)
                w = _coconut_sentinel  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #110 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #110 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #110 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #110 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #110 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #110 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_33[0]  #110 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_33[1]  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_5 = True  #110 (line in Coconut source)
            if _coconut_match_check_5:  #110 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #110 (line in Coconut source)
                    a = _coconut_match_set_name_a  #110 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #110 (line in Coconut source)
                    w = _coconut_match_set_name_w  #110 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_32):  #110 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)
            if _coconut_match_check_5 is False:  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))', _coconut_match_args)  #110 (line in Coconut source)
            return ((a, w), w)  #110 (line in Coconut source)

    return _coconut_tail_call_of(WriterT)(fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runWriterT(m)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #113 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> WriterT w m a -> WriterT w m a
    """  #116 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #117 (line in Coconut source)
    else:  #117 (line in Coconut source)
        @_coconut_mark_as_match  #117 (line in Coconut source)
        def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
            _coconut_match_check_6 = False  #117 (line in Coconut source)
            _coconut_match_temp_34 = False  #117 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                a = _coconut_sentinel  #117 (line in Coconut source)
                w = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #117 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #117 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)  #117 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_35[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_35[1]  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_6 = True  #117 (line in Coconut source)
            if _coconut_match_check_6:  #117 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #117 (line in Coconut source)
                    a = _coconut_match_set_name_a  #117 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #117 (line in Coconut source)
                    w = _coconut_match_set_name_w  #117 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_34):  #117 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
            if _coconut_match_check_6 is False:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))', _coconut_match_args)  #117 (line in Coconut source)
            return (a, func(w))  #117 (line in Coconut source)

    return _coconut_tail_call_of(WriterT)(fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), runWriterT(m)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def mapWriterT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #120 (line in Coconut source)
    """
    mapWriterT :: (m (a, w) -> n (b, w')) -> WriterT w m a -> WriterT w' n b
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(WriterT)(func(runWriterT(m)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriterT)  #120 (line in Coconut source)


__all__ = ["WriterT", "asWriterT", "runWriterT", "execWriterT", "writer", "tell", "listen", "censor", "mapWriterT"]  #127 (line in Coconut source)
