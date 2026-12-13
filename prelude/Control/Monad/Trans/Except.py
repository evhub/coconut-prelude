#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81ac451c

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Except: the ExceptT monad transformer, which adds
exceptions (Left) to an inner monad.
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

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)


class ExceptT(_coconut.collections.namedtuple("ExceptT", ('action',))):  #13 (line in Coconut source)
    """
    newtype ExceptT e m a = ExceptT (m (Either e a))
    -- ExceptT(m) wraps an inner monadic Either; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself
    """  #19 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('action',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> ExceptT:  #21 (line in Coconut source)
        return _coconut_tail_call(ExceptT, pure(Right(x)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ExceptT:  #23 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: ExceptT(pure(Right(func(a)))))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __bind__(self, func: T.Any) -> ExceptT:  #25 (line in Coconut source)
        return _coconut_tail_call(ExceptT, Bind(self, func))  #25 (line in Coconut source)


    @staticmethod  #27 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def __fail__(msg: str) -> ExceptT:  #28 (line in Coconut source)
        return _coconut_tail_call(ExceptT, pure(Left(msg)))  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __alt__(self, other: ExceptT) -> ExceptT:  #30 (line in Coconut source)
        return _coconut_tail_call(ExceptT, (bind)(runExceptT(self), (lambda ea: pure(ea) if (isinstance)(ea, Right) else runExceptT(other))))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __lift__(m: T.Any) -> ExceptT:  #34 (line in Coconut source)
        return _coconut_tail_call(ExceptT, fmap(Right, m))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ExceptT:  #37 (line in Coconut source)
        return _coconut_tail_call(ExceptT.__lift__, liftIO(io))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __throwError__(err: T.Any) -> ExceptT:  #40 (line in Coconut source)
        return _coconut_tail_call(throwE, err)  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> ExceptT:  #42 (line in Coconut source)
        return _coconut_tail_call(catchE, self, handler)  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __local__(self, func: T.Any) -> ExceptT:  #44 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #45 (line in Coconut source)
        return _coconut_tail_call(ExceptT, local(func, runExceptT(self)))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __listen__(self) -> ExceptT:  #48 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import listen  #49 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda a: (a, w), ea)) for [ea, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #50 (line in Coconut source)
        else:  #50 (line in Coconut source)
            @_coconut_tco  #50 (line in Coconut source)
            @_coconut_mark_as_match  #50 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
                _coconut_match_check_0 = False  #50 (line in Coconut source)
                _coconut_match_temp_0 = False  #50 (line in Coconut source)
                _coconut_match_set_name_ea = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    ea = _coconut_sentinel  #50 (line in Coconut source)
                    w = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #50 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #50 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #50 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #50 (line in Coconut source)
                        _coconut_match_set_name_ea = _coconut_match_args[0][0]  #50 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][1]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    if _coconut_match_set_name_ea is not _coconut_sentinel:  #50 (line in Coconut source)
                        ea = _coconut_match_set_name_ea  #50 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #50 (line in Coconut source)
                        w = _coconut_match_set_name_w  #50 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #50 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ExceptT(fmap((def ((ea, w)) => fmap(a => (a, w), ea)), listen(runExceptT(self))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
                if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                    raise _coconut_FunctionMatchError('ExceptT(fmap((def ((ea, w)) => fmap(a => (a, w), ea)), listen(runExceptT(self))))', _coconut_match_args)  #50 (line in Coconut source)
                return _coconut_tail_call(fmap, lambda a: (a, w), ea)  #50 (line in Coconut source)

        return _coconut_tail_call(ExceptT, fmap((((lambda _coconut_lambda_arg_0: ([(fmap(lambda a: (a, w), ea)) for [ea, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(runExceptT(self))))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __pass__(self) -> ExceptT:  #52 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import pass_  #53 (line in Coconut source)
        return _coconut_tail_call(ExceptT, pass_(fmap(_pass_either, runExceptT(self))))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<ExceptT>"  #56 (line in Coconut source)



_nullExceptT: ExceptT = ExceptT(pure(Right(None)))  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


def _pass_either(ea: Either[T.Any, T.Any]) -> (_coconut.typing.Tuple[Either[T.Any, T.Any], _coconut.typing.Callable[[T.Any], T.Any]]):  #62 (line in Coconut source)
    return (Right(ea.x[0]), ea.x[1]) if (isinstance)(ea, Right) else (ea, ident)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pass_either)  #65 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def asExceptT(m: T.Any) -> ExceptT:  #66 (line in Coconut source)
    """
    asExceptT :: ExceptT e m a -> ExceptT e m a
    -- resolves placeholders like pure(x) and lift(m) to ExceptT
    """  #70 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullExceptT)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asExceptT)  #73 (line in Coconut source)

def _continue(ea: Either[T.Any, T.Any], next_cont: T.Any, rest: T.Tuple[T.Any, ...]) -> T.Any:  #74 (line in Coconut source)
    return _run(asExceptT(next_cont(ea.x)), rest) if (isinstance)(ea, Right) else pure(ea)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #77 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _run(m: ExceptT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #78 (line in Coconut source)
    _coconut_match_to_0 = m.action  #79 (line in Coconut source)
    _coconut_match_check_1 = False  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        inner = _coconut_sentinel  #79 (line in Coconut source)
        cont = _coconut_sentinel  #79 (line in Coconut source)
    _coconut_match_temp_2 = Bind  #79 (line in Coconut source)
    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #79 (line in Coconut source)
    _coconut_match_check_1 = True  #79 (line in Coconut source)
    if _coconut_match_check_1:  #79 (line in Coconut source)
        _coconut_match_check_1 = False  #79 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #79 (line in Coconut source)
            if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #79 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #79 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #79 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #79 (line in Coconut source)
                if _coconut_match_temp_3:  #79 (line in Coconut source)
                    _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #79 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #79 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #79 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #79 (line in Coconut source)
                _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                _coconut_match_check_1 = False  #79 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #79 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #79 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)

                if not _coconut_match_check_1:  #79 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #79 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #79 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple):  #79 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #79 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_4) < 2:  #79 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_4),))  #79 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_4[0], _coconut_sentinel)  #79 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_4[1], _coconut_sentinel)  #79 (line in Coconut source)
                        if (_coconut_match_temp_5 is not _coconut_sentinel) and (_coconut_match_temp_6 is not _coconut_sentinel):  #79 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_5  #79 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_6  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                    if _coconut_match_check_1:  #79 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #79 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #79 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #79 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #79 (line in Coconut source)




    if _coconut_match_check_1:  #79 (line in Coconut source)
        return _coconut_tail_call(_run, asExceptT(inner), (cont, conts))  #80 (line in Coconut source)
    result = m.action  #81 (line in Coconut source)
    if not conts:  #82 (line in Coconut source)
        return result  #83 (line in Coconut source)
    next_cont, rest = conts  #84 (line in Coconut source)
    _coconut_match_to_1 = result  #85 (line in Coconut source)
    _coconut_match_check_2 = False  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        a = _coconut_sentinel  #85 (line in Coconut source)
    _coconut_match_temp_8 = Pure  #85 (line in Coconut source)
    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #85 (line in Coconut source)
    _coconut_match_check_2 = True  #85 (line in Coconut source)
    if _coconut_match_check_2:  #85 (line in Coconut source)
        _coconut_match_check_2 = False  #85 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
            if (_coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #85 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_to_1  #85 (line in Coconut source)
                _coconut_match_temp_11 = Right  #85 (line in Coconut source)
                _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #85 (line in Coconut source)
                _coconut_match_temp_15 = _coconut.len(_coconut_match_temp_9) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_9, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #85 (line in Coconut source)
                if _coconut_match_temp_15:  #85 (line in Coconut source)
                    _coconut_match_check_2 = True  #85 (line in Coconut source)
            if _coconut_match_check_2:  #85 (line in Coconut source)
                _coconut_match_check_2 = False  #85 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                    if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_temp_9[0], Right)) and (_coconut.len(_coconut_match_temp_9[0]) >= 1):  #85 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0][0]  #85 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.len(_coconut_match_temp_9[0]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9[0], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_9[0], "_coconut_data_defaults", {}) and _coconut_match_temp_9[0][i] == _coconut.getattr(_coconut_match_temp_9[0], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9[0], "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_9[0], "__match_args__") else _coconut.len(_coconut_match_temp_9[0]) == 1  #85 (line in Coconut source)
                        if _coconut_match_temp_12:  #85 (line in Coconut source)
                            _coconut_match_check_2 = True  #85 (line in Coconut source)
                    if _coconut_match_check_2:  #85 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                            a = _coconut_match_set_name_a  #85 (line in Coconut source)

                if not _coconut_match_check_2:  #85 (line in Coconut source)
                    if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_temp_9[0], Right)):  #85 (line in Coconut source)
                        _coconut_match_check_2 = True  #85 (line in Coconut source)
                    if _coconut_match_check_2:  #85 (line in Coconut source)
                        _coconut_match_check_2 = False  #85 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_9[0]) in _coconut_self_match_types:  #85 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_9[0]  #85 (line in Coconut source)
                                _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #85 (line in Coconut source)

                        if not _coconut_match_check_2:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                            if not _coconut_type(_coconut_match_temp_9[0]) in _coconut_self_match_types:  #85 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #85 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #85 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #85 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #85 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_9[0], _coconut_match_temp_13[0], _coconut_sentinel)  #85 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #85 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_14  #85 (line in Coconut source)
                                    _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #85 (line in Coconut source)





        if not _coconut_match_check_2:  #85 (line in Coconut source)
            if (not _coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #85 (line in Coconut source)
                _coconut_match_check_2 = True  #85 (line in Coconut source)
            if _coconut_match_check_2:  #85 (line in Coconut source)
                _coconut_match_check_2 = False  #85 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #85 (line in Coconut source)
                        _coconut_match_temp_17 = Right  #85 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_17, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_17)  #85 (line in Coconut source)
                        _coconut_match_check_2 = True  #85 (line in Coconut source)
                    if _coconut_match_check_2:  #85 (line in Coconut source)
                        _coconut_match_check_2 = False  #85 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                            if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_to_1, Right)) and (_coconut.len(_coconut_match_to_1) >= 1):  #85 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_to_1[0]  #85 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut.len(_coconut_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_to_1[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_to_1) == 1  #85 (line in Coconut source)
                                if _coconut_match_temp_18:  #85 (line in Coconut source)
                                    _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #85 (line in Coconut source)

                        if not _coconut_match_check_2:  #85 (line in Coconut source)
                            if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_to_1, Right)):  #85 (line in Coconut source)
                                _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                _coconut_match_check_2 = False  #85 (line in Coconut source)
                                if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                                    if _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #85 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_to_1  #85 (line in Coconut source)
                                        _coconut_match_check_2 = True  #85 (line in Coconut source)
                                    if _coconut_match_check_2:  #85 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #85 (line in Coconut source)

                                if not _coconut_match_check_2:  #85 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #85 (line in Coconut source)
                                        _coconut_match_temp_19 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #85 (line in Coconut source)
                                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #85 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_19) < 1:  #85 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #85 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_19[0], _coconut_sentinel)  #85 (line in Coconut source)
                                        if _coconut_match_temp_20 is not _coconut_sentinel:  #85 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_20  #85 (line in Coconut source)
                                            _coconut_match_check_2 = True  #85 (line in Coconut source)
                                    if _coconut_match_check_2:  #85 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #85 (line in Coconut source)





                if not _coconut_match_check_2:  #85 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #85 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple):  #85 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #85 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_21) < 1:  #85 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_21),))  #85 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_21[0], _coconut_sentinel)  #85 (line in Coconut source)
                        if _coconut_match_temp_22 is not _coconut_sentinel:  #85 (line in Coconut source)
                            _coconut_match_temp_24 = Right  #85 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_24, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_24)  #85 (line in Coconut source)
                            _coconut_match_check_2 = True  #85 (line in Coconut source)
                    if _coconut_match_check_2:  #85 (line in Coconut source)
                        _coconut_match_check_2 = False  #85 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                            if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_match_temp_22, Right)) and (_coconut.len(_coconut_match_temp_22) >= 1):  #85 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_22[0]  #85 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.len(_coconut_match_temp_22) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_match_temp_22, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_22, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_22, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 1  #85 (line in Coconut source)
                                if _coconut_match_temp_25:  #85 (line in Coconut source)
                                    _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #85 (line in Coconut source)

                        if not _coconut_match_check_2:  #85 (line in Coconut source)
                            if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_match_temp_22, Right)):  #85 (line in Coconut source)
                                _coconut_match_check_2 = True  #85 (line in Coconut source)
                            if _coconut_match_check_2:  #85 (line in Coconut source)
                                _coconut_match_check_2 = False  #85 (line in Coconut source)
                                if not _coconut_match_check_2 and not TYPE_CHECKING:  #85 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_22) in _coconut_self_match_types:  #85 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_22  #85 (line in Coconut source)
                                        _coconut_match_check_2 = True  #85 (line in Coconut source)
                                    if _coconut_match_check_2:  #85 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #85 (line in Coconut source)

                                if not _coconut_match_check_2:  #85 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #85 (line in Coconut source)
                                    if not _coconut_type(_coconut_match_temp_22) in _coconut_self_match_types:  #85 (line in Coconut source)
                                        _coconut_match_temp_26 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #85 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple):  #85 (line in Coconut source)
                                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #85 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_26) < 1:  #85 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #85 (line in Coconut source)
                                        _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_22, _coconut_match_temp_26[0], _coconut_sentinel)  #85 (line in Coconut source)
                                        if _coconut_match_temp_27 is not _coconut_sentinel:  #85 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_27  #85 (line in Coconut source)
                                            _coconut_match_check_2 = True  #85 (line in Coconut source)
                                    if _coconut_match_check_2:  #85 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #85 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #85 (line in Coconut source)








    if _coconut_match_check_2:  #85 (line in Coconut source)
        return _coconut_tail_call(_run, asExceptT(next_cont(a)), rest)  #86 (line in Coconut source)
    return _coconut_tail_call((bind), result, (lambda ea: _continue(ea, next_cont, rest)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #89 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def runExceptT(m: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    runExceptT :: ExceptT e m a -> m (Either e a)
    """  #93 (line in Coconut source)
    return _coconut_tail_call(_run, asExceptT(m), ())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptT)  #96 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def except_(e: Either[T.Any, T.Any]) -> ExceptT:  #97 (line in Coconut source)
    """
    except :: Monad m => Either e a -> ExceptT e m a
    """  #100 (line in Coconut source)
    return _coconut_tail_call(ExceptT, pure(e))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #103 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def throwE(err: T.Any) -> ExceptT:  #104 (line in Coconut source)
    """
    throwE :: Monad m => e -> ExceptT e m a
    """  #107 (line in Coconut source)
    return _coconut_tail_call(ExceptT, pure(Left(err)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwE)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def catchE(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> ExceptT:  #111 (line in Coconut source)
    """
    catchE :: Monad m => ExceptT e m a -> (e -> ExceptT e' m a) -> ExceptT e' m a
    """  #114 (line in Coconut source)
    return _coconut_tail_call(ExceptT, (bind)(runExceptT(m), (lambda ea: runExceptT(handler(ea.x)) if (isinstance)(ea, Left) else pure(ea))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchE)  #117 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def handleE(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #118 (line in Coconut source)
    """
    handleE :: Monad m => (e -> ExceptT e' m a) -> ExceptT e m a -> ExceptT e' m a
    """  #121 (line in Coconut source)
    return _coconut_tail_call(catchE, m, handler)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleE)  #124 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def tryE(m: T.Any) -> ExceptT:  #125 (line in Coconut source)
    """
    tryE :: Monad m => ExceptT e m a -> ExceptT e m (Either e a)
    """  #128 (line in Coconut source)
    return _coconut_tail_call(ExceptT, fmap(Right, runExceptT(m)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryE)  #131 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def finallyE(m: T.Any, closer: T.Any) -> ExceptT:  #132 (line in Coconut source)
    """
    finallyE :: Monad m => ExceptT e m a -> ExceptT e m () -> ExceptT e m a
    """  #135 (line in Coconut source)
    return _coconut_tail_call(ExceptT, (bind)(runExceptT(m), (lambda ea: (bind)(runExceptT(closer), (lambda eb: pure(ea if (isinstance)(eb, Right) else eb))))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finallyE)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def withExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #139 (line in Coconut source)
    """
    withExceptT :: Functor m => (e -> e') -> ExceptT e m a -> ExceptT e' m a
    """  #142 (line in Coconut source)
    return _coconut_tail_call(ExceptT, fmap(lambda ea: Left(func(ea.x)) if (isinstance)(ea, Left) else ea, runExceptT(m)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExceptT)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def mapExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #146 (line in Coconut source)
    """
    mapExceptT :: (m (Either e a) -> n (Either e' b)) -> ExceptT e m a -> ExceptT e' n b
    """  #149 (line in Coconut source)
    return _coconut_tail_call(ExceptT, func(runExceptT(m)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExceptT)  #152 (line in Coconut source)

__all__ = ["ExceptT", "asExceptT", "runExceptT", "except_", "throwE", "catchE", "handleE", "tryE", "finallyE", "withExceptT", "mapExceptT"]  #153 (line in Coconut source)
