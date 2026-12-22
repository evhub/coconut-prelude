#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe326be41

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/State/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.State: the StateT monad transformer, which adds a
state to an inner monad.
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
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class StateT(_coconut.collections.namedtuple("StateT", ('action',)), Monadic[T.Any]):  #12 (line in Coconut source)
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
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> StateT:  #21 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: pure((x, s)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> StateT:  #23 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: StateT(lambda s: pure((func(a), s))))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: T.Any) -> StateT:  #26 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> StateT:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda _: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __empty__() -> StateT:  #34 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda _: empty)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __alt__(self, other: StateT) -> StateT:  #36 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: alt(runStateT(self, s), runStateT(other, s)))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __lift__(m: T.Any) -> StateT:  #39 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: fmap(lambda a: (a, s), m))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __liftIO__(io: T.Any) -> StateT:  #42 (line in Coconut source)
        return _coconut_tail_call_of(StateT.__lift__)(liftIO(io))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> StateT:  #44 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #45 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: catchError(runStateT(self, s), lambda e: runStateT(handler(e), s)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __state__(func: T.Any) -> StateT:  #49 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: pure(func(s)))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __local__(self, func: T.Any) -> StateT:  #51 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #52 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: local(func, runStateT(self, s)))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __listen__(self) -> StateT:  #55 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import listen  #56 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                s = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
            else:  #57 (line in Coconut source)
                try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #57 (line in Coconut source)
                except _coconut.NameError: pass  #57 (line in Coconut source)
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
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #57 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #57 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #57 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_2[1]  #57 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #57 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #57 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_s2 = _coconut_match_temp_3[1]  #57 (line in Coconut source)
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
        return _coconut_tail_call_of(StateT)(lambda s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), s2)) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, s2] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, ))))), listen(runStateT(self, s))))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __pass__(self) -> StateT:  #59 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import pass_  #60 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                s = _coconut.typing.cast(_coconut.typing.Any, None)  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #61 (line in Coconut source)
                except _coconut.NameError: pass  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((a, s2), f)) for [_coconut_lambda_arg_0_0, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                @_coconut_mark_as_match  #61 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)
                    _coconut_match_temp_4 = False  #61 (line in Coconut source)
                    _coconut_match_temp_5 = False  #61 (line in Coconut source)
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
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #61 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #61 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #61 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #61 (line in Coconut source)
                            _coconut_match_set_name_s2 = _coconut_match_temp_6[1]  #61 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #61 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #61 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_7[0]  #61 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_7[1]  #61 (line in Coconut source)
                                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                    _coconut_match_check_1 = True  #61 (line in Coconut source)
                    if _coconut_match_check_1:  #61 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #61 (line in Coconut source)
                            a = _coconut_match_set_name_a  #61 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #61 (line in Coconut source)
                            f = _coconut_match_set_name_f  #61 (line in Coconut source)
                        if _coconut_match_set_name_s2 is not _coconut_sentinel:  #61 (line in Coconut source)
                            s2 = _coconut_match_set_name_s2  #61 (line in Coconut source)
                    if _coconut_match_check_1 and (_coconut_match_temp_4 or _coconut_match_temp_5):  #61 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'StateT(s => pass_(fmap((def (((a, f), s2)) => ((a, s2), f)), runStateT(self, s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #61 (line in Coconut source)
                        raise _coconut_FunctionMatchError('StateT(s => pass_(fmap((def (((a, f), s2)) => ((a, s2), f)), runStateT(self, s))))', _coconut_match_args)  #61 (line in Coconut source)
                    return ((a, s2), f)  #61 (line in Coconut source)

            return _coconut_lambda_1  #61 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(lambda s: pass_(fmap((((lambda _coconut_lambda_arg_0: ([(((a, s2), f)) for [_coconut_lambda_arg_0_0, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, f] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, ))))), runStateT(self, s))))  #61 (line in Coconut source)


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
    return _coconut_tail_call_of((asTypeOf))(m, _nullStateT)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStateT)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _run(m: StateT, s: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #77 (line in Coconut source)
    while True:  #77 (line in Coconut source)
        _coconut_match_to_0 = m.action  #78 (line in Coconut source)
        _coconut_match_check_2 = False  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_temp_8 = False  # type: _coconut.bool  #78 (line in Coconut source)
            inner = _coconut_sentinel  #78 (line in Coconut source)
            cont = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_temp_9 = Bind  #78 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_9)):  #78 (line in Coconut source)
            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_9, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_9)  #78 (line in Coconut source)
            _coconut_match_check_2 = True  #78 (line in Coconut source)
        if _coconut_match_check_2:  #78 (line in Coconut source)
            _coconut_match_check_2 = False  #78 (line in Coconut source)
            if not _coconut_match_check_2 and not TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_temp_10:  #78 (line in Coconut source)
                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_to_0  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #78 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_11) >= 2:  #78 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_11[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_11[1]  #78 (line in Coconut source)
                        _coconut_match_temp_12 = (_coconut.len(_coconut_match_temp_11) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_11) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_11[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_11) == 2  #78 (line in Coconut source)
                        if _coconut_match_temp_12:  #78 (line in Coconut source)
                            _coconut_match_check_2 = True  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #78 (line in Coconut source)

            if not _coconut_match_check_2:  #78 (line in Coconut source)
                if not _coconut_match_temp_10:  #78 (line in Coconut source)
                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_0, Bind)  #78 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Bind, _coconut_match_to_0)  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Bind, _coconut_match_to_0)  #78 (line in Coconut source)
                    _coconut_match_check_2 = True  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    _coconut_match_check_2 = False  #78 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #78 (line in Coconut source)
                        if _coconut_match_temp_8:  #78 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #78 (line in Coconut source)
                            _coconut_match_check_2 = True  #78 (line in Coconut source)

                    if not _coconut_match_check_2:  #78 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
                        if not _coconut_match_temp_8:  #78 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_13) is not _coconut.tuple:  #78 (line in Coconut source)
                                raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #78 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 2:  #78 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #78 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #78 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_13[1], _coconut_sentinel)  #78 (line in Coconut source)
                            if (_coconut_match_temp_14 is not _coconut_sentinel) and (_coconut_match_temp_15 is not _coconut_sentinel):  #78 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_14  #78 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_15  #78 (line in Coconut source)
                                _coconut_match_check_2 = True  #78 (line in Coconut source)
                        if _coconut_match_check_2:  #78 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #78 (line in Coconut source)




        if _coconut_match_check_2:  #78 (line in Coconut source)
            try:  #79 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #79 (line in Coconut source)
            except _coconut.NameError:  #79 (line in Coconut source)
                _coconut_tre_check_0 = False  #79 (line in Coconut source)
            if _coconut_tre_check_0:  #79 (line in Coconut source)
                (m, s, conts,) = (asStateT(inner), s, (cont, conts),)  #79 (line in Coconut source)
                continue  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(inner), s, (cont, conts))  #79 (line in Coconut source)

        result = m.action(s)  #80 (line in Coconut source)
        if not conts:  #81 (line in Coconut source)
            return result  #82 (line in Coconut source)
        next_cont, rest = conts  #83 (line in Coconut source)
        _coconut_match_to_1 = result  #84 (line in Coconut source)
        _coconut_match_check_3 = False  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_temp_16 = False  # type: _coconut.bool  #84 (line in Coconut source)
            a = _coconut_sentinel  #84 (line in Coconut source)
            new_s = _coconut_sentinel  #84 (line in Coconut source)
        _coconut_match_temp_17 = Pure  #84 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_17)):  #84 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.getattr(_coconut_match_temp_17, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_17)  #84 (line in Coconut source)
            _coconut_match_check_3 = True  #84 (line in Coconut source)
        _coconut_match_temp_19 = False  #84 (line in Coconut source)
        _coconut_match_temp_20 = False  #84 (line in Coconut source)
        if _coconut_match_check_3:  #84 (line in Coconut source)
            _coconut_match_check_3 = False  #84 (line in Coconut source)
            if not _coconut_match_check_3 and not TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_temp_21 = False  #84 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_temp_18:  #84 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_to_1  #84 (line in Coconut source)
                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_tuple_getitem(_coconut_match_temp_22, _coconut_all_fields)  #84 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_23) >= 1:  #84 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #84 (line in Coconut source)
                        _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_23) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_23) <= _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {}) and _coconut_match_temp_23[i] == _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_22, "__match_args__") else _coconut.len(_coconut_match_temp_23) == 1  #84 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_25):  #84 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #84 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_24[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_new_s = _coconut_match_temp_24[1]  #84 (line in Coconut source)
                            _coconut_match_check_3 = True  #84 (line in Coconut source)
                if _coconut_match_check_3:  #84 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                        a = _coconut_match_set_name_a  #84 (line in Coconut source)
                    if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                        new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_21):  #84 (line in Coconut source)
                    _coconut_match_temp_19 = True  #84 (line in Coconut source)

            if not _coconut_match_check_3:  #84 (line in Coconut source)
                if not _coconut_match_temp_18:  #84 (line in Coconut source)
                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #84 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_self_match(Pure, _coconut_match_to_1)  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_self_match(Pure, _coconut_match_to_1)  #84 (line in Coconut source)
                    _coconut_match_check_3 = True  #84 (line in Coconut source)
                _coconut_match_temp_26 = False  #84 (line in Coconut source)
                _coconut_match_temp_27 = False  #84 (line in Coconut source)
                if _coconut_match_check_3:  #84 (line in Coconut source)
                    _coconut_match_check_3 = False  #84 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #84 (line in Coconut source)
                        _coconut_match_temp_28 = False  #84 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
                        _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
                        if (_coconut_match_temp_16) and ((_coconut.isinstance(_coconut_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2):  #84 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #84 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_to_1[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_new_s = _coconut_match_to_1[1]  #84 (line in Coconut source)
                            _coconut_match_check_3 = True  #84 (line in Coconut source)
                        if _coconut_match_check_3:  #84 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                                a = _coconut_match_set_name_a  #84 (line in Coconut source)
                            if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                                new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
                        if _coconut_match_check_3 and (_coconut_match_temp_28):  #84 (line in Coconut source)
                            _coconut_match_temp_26 = True  #84 (line in Coconut source)

                    if not _coconut_match_check_3:  #84 (line in Coconut source)
                        _coconut_match_temp_29 = False  #84 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #84 (line in Coconut source)
                        _coconut_match_set_name_new_s = _coconut_sentinel  #84 (line in Coconut source)
                        if not _coconut_match_temp_16:  #84 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_30) is not _coconut.tuple:  #84 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #84 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_30) < 1:  #84 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_30),))  #84 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_30[0], _coconut_sentinel)  #84 (line in Coconut source)
                            if (_coconut_match_temp_31 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #84 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #84 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_31[0]  #84 (line in Coconut source)
                                _coconut_match_set_name_new_s = _coconut_match_temp_31[1]  #84 (line in Coconut source)
                                _coconut_match_check_3 = True  #84 (line in Coconut source)
                        if _coconut_match_check_3:  #84 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #84 (line in Coconut source)
                                a = _coconut_match_set_name_a  #84 (line in Coconut source)
                            if _coconut_match_set_name_new_s is not _coconut_sentinel:  #84 (line in Coconut source)
                                new_s = _coconut_match_set_name_new_s  #84 (line in Coconut source)
                        if _coconut_match_check_3 and (_coconut_match_temp_29):  #84 (line in Coconut source)
                            _coconut_match_temp_27 = True  #84 (line in Coconut source)


                if _coconut_match_check_3 and (_coconut_match_temp_26 or _coconut_match_temp_27):  #84 (line in Coconut source)
                    _coconut_match_temp_20 = True  #84 (line in Coconut source)


        if _coconut_match_check_3 and (_coconut_match_temp_19 or _coconut_match_temp_20):  #84 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
        if _coconut_match_check_3:  #84 (line in Coconut source)
            try:  #85 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #85 (line in Coconut source)
            except _coconut.NameError:  #85 (line in Coconut source)
                _coconut_tre_check_0 = False  #85 (line in Coconut source)
            if _coconut_tre_check_0:  #85 (line in Coconut source)
                (m, s, conts,) = (asStateT(next_cont(a)), new_s, rest,)  #85 (line in Coconut source)
                continue  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), new_s, rest)  #85 (line in Coconut source)

        @_coconut_tco  #86 (line in Coconut source)
        @_coconut_mark_as_match  #86 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
            _coconut_match_check_4 = False  #86 (line in Coconut source)
            _coconut_match_temp_32 = False  #86 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                a = _coconut_sentinel  #86 (line in Coconut source)
                s2 = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #86 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #86 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #86 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_33[0]  #86 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_33[1]  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_4 = True  #86 (line in Coconut source)
            if _coconut_match_check_4:  #86 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #86 (line in Coconut source)
                    a = _coconut_match_set_name_a  #86 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #86 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #86 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_32):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
            if _coconut_match_check_4 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a, s2)) => _run(asStateT(next_cont(a)), s2, rest))', _coconut_match_args)  #86 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), s2, rest)  #86 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_2))  #86 (line in Coconut source)
        return None  #77 (line in Coconut source)


_coconut_recursive_func_0 = _run  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #77 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def runStateT(m: T.Any, s: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    runStateT :: StateT s m a -> s -> m (a, s)
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asStateT(m), s, ())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateT)  #89 (line in Coconut source)


def evalStateT(m: T.Any, s: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    evalStateT :: Monad m => StateT s m a -> s -> m a
    """  #99 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((0)), runStateT(m, s))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateT)  #96 (line in Coconut source)


def execStateT(m: T.Any, s: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    execStateT :: Monad m => StateT s m a -> s -> m s
    """  #106 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((1)), runStateT(m, s))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateT)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> StateT:  #110 (line in Coconut source)
    """
    state :: Monad m => (s -> (a, s)) -> StateT s m a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: pure(func(s)))  #114 (line in Coconut source)


#: get :: Monad m => StateT s m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #110 (line in Coconut source)


get: StateT = StateT(lambda s: pure((s, s)))  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def put(s: T.Any) -> StateT:  #121 (line in Coconut source)
    """
    put :: Monad m => s -> StateT s m ()
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda _: pure(((), s)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #128 (line in Coconut source)
    """
    modify :: Monad m => (s -> s) -> StateT s m ()
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: pure(((), func(s))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #128 (line in Coconut source)


modify_ = modify  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #138 (line in Coconut source)
    """
    gets :: Monad m => (s -> a) -> StateT s m a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: pure((func(s), s)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def mapStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #145 (line in Coconut source)
    """
    mapStateT :: (m (a, s) -> n (b, s)) -> StateT s m a -> StateT s n b
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: func(runStateT(m, s)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateT)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def withStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #152 (line in Coconut source)
    """
    withStateT :: (s -> s) -> StateT s m a -> StateT s m a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: runStateT(m, func(s)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStateT)  #152 (line in Coconut source)


__all__ = ["StateT", "asStateT", "runStateT", "evalStateT", "execStateT", "state", "get", "put", "modify", "modify_", "gets", "mapStateT", "withStateT"]  #159 (line in Coconut source)
