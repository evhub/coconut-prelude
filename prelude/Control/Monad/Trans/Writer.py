#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31edf3cf

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Writer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Writer: the WriterT monad transformer, which adds an
accumulated Monoid output to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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


class WriterT(_coconut.collections.namedtuple("WriterT", ('action',))):  #12 (line in Coconut source)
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

    @staticmethod  #19 (line in Coconut source)
    @_coconut_tco  #20 (line in Coconut source)
    def __pure__(x: T.Any) -> WriterT:  #20 (line in Coconut source)
        return _coconut_tail_call(WriterT, pure((x, mempty)))  #20 (line in Coconut source)


    @_coconut_tco  #22 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WriterT:  #22 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: WriterT(pure((func(a), mempty))))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __bind__(self, func: T.Any) -> WriterT:  #24 (line in Coconut source)
        return _coconut_tail_call(WriterT, Bind(self, func))  #24 (line in Coconut source)


    @staticmethod  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __fail__(msg: str) -> WriterT:  #27 (line in Coconut source)
        from prelude.base.classes import fail  #28 (line in Coconut source)
        return _coconut_tail_call(WriterT, fail(msg))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterT:  #32 (line in Coconut source)
        return _coconut_tail_call(WriterT, fmap(lambda a: (a, mempty), m))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterT:  #35 (line in Coconut source)
        return _coconut_tail_call(WriterT.__lift__, liftIO(io))  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> WriterT:  #37 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #38 (line in Coconut source)
        return _coconut_tail_call(WriterT, catchError(runWriterT(self), lambda e: runWriterT(handler(e))))  #39 (line in Coconut source)


    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<WriterT>"  #41 (line in Coconut source)



_nullWriterT: WriterT = WriterT(pure((None, mempty)))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def asWriterT(m: T.Any) -> WriterT:  #47 (line in Coconut source)
    """
    asWriterT :: WriterT w m a -> WriterT w m a
    -- resolves placeholders like pure(x) and lift(m) to WriterT
    """  #51 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullWriterT)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterT)  #54 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _run(m: WriterT, acc: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #55 (line in Coconut source)
    _coconut_match_to_0 = m.action  #56 (line in Coconut source)
    _coconut_match_check_0 = False  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        inner = _coconut_sentinel  #56 (line in Coconut source)
        cont = _coconut_sentinel  #56 (line in Coconut source)
    _coconut_match_temp_1 = Bind  #56 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #56 (line in Coconut source)
    _coconut_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_match_check_0:  #56 (line in Coconut source)
        _coconut_match_check_0 = False  #56 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #56 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #56 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #56 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #56 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #56 (line in Coconut source)
                if _coconut_match_temp_2:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #56 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #56 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #56 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #56 (line in Coconut source)
                _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_check_0 = False  #56 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #56 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #56 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)

                if not _coconut_match_check_0:  #56 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #56 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #56 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #56 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #56 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #56 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #56 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 2:  #56 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #56 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #56 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[1], _coconut_sentinel)  #56 (line in Coconut source)
                        if (_coconut_match_temp_4 is not _coconut_sentinel) and (_coconut_match_temp_5 is not _coconut_sentinel):  #56 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_4  #56 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_5  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    if _coconut_match_check_0:  #56 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #56 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #56 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #56 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #56 (line in Coconut source)




    if _coconut_match_check_0:  #56 (line in Coconut source)
        return _coconut_tail_call(_run, asWriterT(inner), acc, (cont, conts))  #57 (line in Coconut source)
    result = m.action  #58 (line in Coconut source)
    if not conts:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            @_coconut_mark_as_match  #60 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
                _coconut_match_check_1 = False  #60 (line in Coconut source)
                _coconut_match_temp_6 = False  #60 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    a = _coconut_sentinel  #60 (line in Coconut source)
                    w = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #60 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #60 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #60 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #60 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #60 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][1]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                        a = _coconut_match_set_name_a  #60 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #60 (line in Coconut source)
                        w = _coconut_match_set_name_w  #60 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_6):  #60 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, w)) => (a, mappend(acc, w))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
                if _coconut_match_check_1 is False:  #60 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return fmap((def ((a, w)) => (a, mappend(acc, w))), result)', _coconut_match_args)  #60 (line in Coconut source)
                return (a, mappend(acc, w))  #60 (line in Coconut source)

        return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #60 (line in Coconut source)
    next_cont, rest = conts  #61 (line in Coconut source)
    _coconut_match_to_1 = result  #62 (line in Coconut source)
    _coconut_match_check_2 = False  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        a = _coconut_sentinel  #62 (line in Coconut source)
        w = _coconut_sentinel  #62 (line in Coconut source)
    _coconut_match_temp_8 = Pure  #62 (line in Coconut source)
    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #62 (line in Coconut source)
    _coconut_match_check_2 = True  #62 (line in Coconut source)
    _coconut_match_temp_16 = False  #62 (line in Coconut source)
    _coconut_match_temp_17 = False  #62 (line in Coconut source)
    if _coconut_match_check_2:  #62 (line in Coconut source)
        _coconut_match_check_2 = False  #62 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_match_temp_10 = False  #62 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #62 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #62 (line in Coconut source)
            if (_coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #62 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_to_1  #62 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_9[0]) == 2):  #62 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_9[0], _coconut.str_like_types)  #62 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9[0][0]  #62 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_9[0][1]  #62 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.len(_coconut_match_temp_9) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_9, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #62 (line in Coconut source)
                    if _coconut_match_temp_11:  #62 (line in Coconut source)
                        _coconut_match_check_2 = True  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #62 (line in Coconut source)
                    a = _coconut_match_set_name_a  #62 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #62 (line in Coconut source)
                    w = _coconut_match_set_name_w  #62 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_10):  #62 (line in Coconut source)
                _coconut_match_temp_16 = True  #62 (line in Coconut source)

        if not _coconut_match_check_2:  #62 (line in Coconut source)
            if (not _coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #62 (line in Coconut source)
                _coconut_match_check_2 = True  #62 (line in Coconut source)
            _coconut_match_temp_18 = False  #62 (line in Coconut source)
            _coconut_match_temp_19 = False  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)
                _coconut_match_check_2 = False  #62 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_temp_12 = False  #62 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #62 (line in Coconut source)
                    if (_coconut_type(_coconut_match_to_1) in _coconut_self_match_types) and (_coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_to_1) == 2):  #62 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #62 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_to_1[0]  #62 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_to_1[1]  #62 (line in Coconut source)
                        _coconut_match_check_2 = True  #62 (line in Coconut source)
                    if _coconut_match_check_2:  #62 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #62 (line in Coconut source)
                            a = _coconut_match_set_name_a  #62 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #62 (line in Coconut source)
                            w = _coconut_match_set_name_w  #62 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_12):  #62 (line in Coconut source)
                        _coconut_match_temp_18 = True  #62 (line in Coconut source)

                if not _coconut_match_check_2:  #62 (line in Coconut source)
                    _coconut_match_temp_15 = False  #62 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #62 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #62 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #62 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #62 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #62 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_13) < 1:  #62 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #62 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_13[0], _coconut_sentinel)  #62 (line in Coconut source)
                        if (_coconut_match_temp_14 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_14) == 2):  #62 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #62 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_14[0]  #62 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_14[1]  #62 (line in Coconut source)
                            _coconut_match_check_2 = True  #62 (line in Coconut source)
                    if _coconut_match_check_2:  #62 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #62 (line in Coconut source)
                            a = _coconut_match_set_name_a  #62 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #62 (line in Coconut source)
                            w = _coconut_match_set_name_w  #62 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_15):  #62 (line in Coconut source)
                        _coconut_match_temp_19 = True  #62 (line in Coconut source)


            if _coconut_match_check_2 and (_coconut_match_temp_18 or _coconut_match_temp_19):  #62 (line in Coconut source)
                _coconut_match_temp_17 = True  #62 (line in Coconut source)


    if _coconut_match_check_2 and (_coconut_match_temp_16 or _coconut_match_temp_17):  #62 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)
    if _coconut_match_check_2:  #62 (line in Coconut source)
        return _coconut_tail_call(_run, asWriterT(next_cont(a)), mappend(acc, w), rest)  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_mark_as_match  #64 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        _coconut_match_check_3 = False  #64 (line in Coconut source)
        _coconut_match_temp_20 = False  #64 (line in Coconut source)
        _coconut_match_set_name_a2 = _coconut_sentinel  #64 (line in Coconut source)
        _coconut_match_set_name_w2 = _coconut_sentinel  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            a2 = _coconut_sentinel  #64 (line in Coconut source)
            w2 = _coconut_sentinel  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #64 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #64 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #64 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #64 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #64 (line in Coconut source)
                _coconut_match_temp_20 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #64 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut_match_args[0][0]  #64 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut_match_args[0][1]  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_3 = True  #64 (line in Coconut source)
        if _coconut_match_check_3:  #64 (line in Coconut source)
            if _coconut_match_set_name_a2 is not _coconut_sentinel:  #64 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #64 (line in Coconut source)
            if _coconut_match_set_name_w2 is not _coconut_sentinel:  #64 (line in Coconut source)
                w2 = _coconut_match_set_name_w2  #64 (line in Coconut source)
        if _coconut_match_check_3 and (_coconut_match_temp_20):  #64 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
        if _coconut_match_check_3 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('return result `bind` (def ((a2, w2)) => _run(asWriterT(next_cont(a2)), mappend(acc, w2), rest))', _coconut_match_args)  #64 (line in Coconut source)
        return _coconut_tail_call(_run, asWriterT(next_cont(a2)), mappend(acc, w2), rest)  #64 (line in Coconut source)

    return _coconut_tail_call((bind), result, (_coconut_lambda_1))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #66 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def runWriterT(m: T.Any) -> T.Any:  #67 (line in Coconut source)
    """
    runWriterT :: WriterT w m a -> m (a, w)
    """  #70 (line in Coconut source)
    return _coconut_tail_call(_run, asWriterT(m), mempty, ())  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterT)  #73 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def execWriterT(m: T.Any) -> T.Any:  #74 (line in Coconut source)
    """
    execWriterT :: Monad m => WriterT w m a -> m w
    """  #77 (line in Coconut source)
    return _coconut_tail_call(fmap, _coconut.operator.itemgetter((1)), runWriterT(m))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterT)  #80 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterT:  #81 (line in Coconut source)
    """
    writer :: Monad m => (a, w) -> WriterT w m a
    """  #84 (line in Coconut source)
    return _coconut_tail_call(WriterT, pure(aw))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def tell(w: T.Any) -> WriterT:  #88 (line in Coconut source)
    """
    tell :: Monad m => w -> WriterT w m ()
    """  #91 (line in Coconut source)
    return _coconut_tail_call(WriterT, pure(((), w)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def listen(m: T.Any) -> WriterT:  #95 (line in Coconut source)
    """
    listen :: Monad m => WriterT w m a -> WriterT w m (a, w)
    """  #98 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        @_coconut_mark_as_match  #99 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
            _coconut_match_check_4 = False  #99 (line in Coconut source)
            _coconut_match_temp_21 = False  #99 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                a = _coconut_sentinel  #99 (line in Coconut source)
                w = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #99 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #99 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #99 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #99 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #99 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][1]  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_4 = True  #99 (line in Coconut source)
            if _coconut_match_check_4:  #99 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #99 (line in Coconut source)
                    a = _coconut_match_set_name_a  #99 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #99 (line in Coconut source)
                    w = _coconut_match_set_name_w  #99 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_21):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
            if _coconut_match_check_4 is False:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => ((a, w), w)), runWriterT(m)))', _coconut_match_args)  #99 (line in Coconut source)
            return ((a, w), w)  #99 (line in Coconut source)

    return _coconut_tail_call(WriterT, fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runWriterT(m)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #102 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> WriterT w m a -> WriterT w m a
    """  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        @_coconut_mark_as_match  #106 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
            _coconut_match_check_5 = False  #106 (line in Coconut source)
            _coconut_match_temp_22 = False  #106 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                a = _coconut_sentinel  #106 (line in Coconut source)
                w = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #106 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #106 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #106 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #106 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #106 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #106 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #106 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][1]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_5 = True  #106 (line in Coconut source)
            if _coconut_match_check_5:  #106 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #106 (line in Coconut source)
                    a = _coconut_match_set_name_a  #106 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #106 (line in Coconut source)
                    w = _coconut_match_set_name_w  #106 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_22):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
            if _coconut_match_check_5 is False:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('WriterT(fmap((def ((a, w)) => (a, func(w))), runWriterT(m)))', _coconut_match_args)  #106 (line in Coconut source)
            return (a, func(w))  #106 (line in Coconut source)

    return _coconut_tail_call(WriterT, fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runWriterT(m)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #108 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def mapWriterT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #109 (line in Coconut source)
    """
    mapWriterT :: (m (a, w) -> n (b, w')) -> WriterT w m a -> WriterT w' n b
    """  #112 (line in Coconut source)
    return _coconut_tail_call(WriterT, func(runWriterT(m)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriterT)  #115 (line in Coconut source)

__all__ = ["WriterT", "asWriterT", "runWriterT", "execWriterT", "writer", "tell", "listen", "censor", "mapWriterT"]  #116 (line in Coconut source)
