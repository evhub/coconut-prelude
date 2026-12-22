#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83c5e1f9

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Maybe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Maybe: the MaybeT monad transformer, which adds
failure (Nothing) to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)


class MaybeT(_coconut.collections.namedtuple("MaybeT", ('action',)), Monadic[T.Any]):  #13 (line in Coconut source)
    """
    newtype MaybeT m a = MaybeT {runMaybeT :: m (Maybe a)}
    -- MaybeT(m) wraps an inner monadic Maybe; binds are run by a loop, so
    --  long chains of binds run in constant stack space when the inner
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
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> MaybeT:  #21 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(pure(Just(x)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> MaybeT:  #23 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: MaybeT(pure(Just(func(a)))))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __bind__(self, func: T.Any) -> MaybeT:  #25 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(Bind(self, func))  #25 (line in Coconut source)


    @staticmethod  #27 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def __fail__(msg: str) -> MaybeT:  #28 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(pure(nothing))  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def __empty__() -> MaybeT:  #31 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(pure(nothing))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __alt__(self, other: MaybeT) -> MaybeT:  #33 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)((bind)(runMaybeT(self), (lambda ma: pure(ma) if (isinstance)(ma, Just) else runMaybeT(other))))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __lift__(m: T.Any) -> MaybeT:  #37 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(fmap(Just, m))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __liftIO__(io: T.Any) -> MaybeT:  #40 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT.__lift__)(liftIO(io))  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __local__(self, func: T.Any) -> MaybeT:  #42 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #43 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(local(func, runMaybeT(self)))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __listen__(self) -> MaybeT:  #46 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import listen  #47 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda a: (a, w), ma)) for [ma, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #48 (line in Coconut source)
        else:  #48 (line in Coconut source)
            @_coconut_mark_as_match  #48 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
                _coconut_match_check_0 = False  #48 (line in Coconut source)
                _coconut_match_temp_0 = False  #48 (line in Coconut source)
                _coconut_match_set_name_ma = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    ma = _coconut_sentinel  #48 (line in Coconut source)
                    w = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #48 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #48 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #48 (line in Coconut source)
                        _coconut_match_set_name_ma = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_1[1]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    if _coconut_match_set_name_ma is not _coconut_sentinel:  #48 (line in Coconut source)
                        ma = _coconut_match_set_name_ma  #48 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #48 (line in Coconut source)
                        w = _coconut_match_set_name_w  #48 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #48 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'MaybeT(fmap((def ((ma, w)) => fmap(a => (a, w), ma)), listen(runMaybeT(self))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
                if _coconut_match_check_0 is False:  #48 (line in Coconut source)
                    raise _coconut_FunctionMatchError('MaybeT(fmap((def ((ma, w)) => fmap(a => (a, w), ma)), listen(runMaybeT(self))))', _coconut_match_args)  #48 (line in Coconut source)
                return fmap(lambda a: (a, w), ma)  #48 (line in Coconut source)

        return _coconut_tail_call_of(MaybeT)(fmap((((lambda _coconut_lambda_arg_0: ([(fmap(lambda a: (a, w), ma)) for [ma, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(runMaybeT(self))))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __pass__(self) -> MaybeT:  #50 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import pass_  #51 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(pass_(fmap(lambda ma: (Just(ma.x[0]), ma.x[1]) if (isinstance)(ma, Just) else (ma, ident), runMaybeT(self))))  #52 (line in Coconut source)


    def __repr__(self) -> str:  #54 (line in Coconut source)
        return "<MaybeT>"  #54 (line in Coconut source)



_nullMaybeT: MaybeT = MaybeT(pure(nothing))  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def asMaybeT(m: T.Any) -> MaybeT:  #60 (line in Coconut source)
    """
    asMaybeT :: MaybeT m a -> MaybeT m a
    -- resolves placeholders like pure(x) and lift(m) to MaybeT
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullMaybeT)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMaybeT)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _continue(ma: Maybe[T.Any], next_cont: T.Any, rest: T.Tuple[T.Any, ...]) -> T.Any:  #68 (line in Coconut source)
    if (isinstance)(ma, Just):  #69 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asMaybeT(next_cont(ma.x)), rest)  #69 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #68 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _run(m: MaybeT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #72 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_match_to_0 = m.action  #73 (line in Coconut source)
        _coconut_match_check_1 = False  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_2 = False  # type: _coconut.bool  #73 (line in Coconut source)
            inner = _coconut_sentinel  #73 (line in Coconut source)
            cont = _coconut_sentinel  #73 (line in Coconut source)
        _coconut_match_temp_3 = Bind  #73 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_3)):  #73 (line in Coconut source)
            _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #73 (line in Coconut source)
            _coconut_match_check_1 = True  #73 (line in Coconut source)
        if _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_check_1 = False  #73 (line in Coconut source)
            if not _coconut_match_check_1 and not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_temp_4:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_to_0  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #73 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_5) >= 2:  #73 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #73 (line in Coconut source)
                        _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 2  #73 (line in Coconut source)
                        if _coconut_match_temp_6:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #73 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #73 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                if not _coconut_match_temp_4:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_0, Bind)  #73 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(Bind, _coconut_match_to_0)  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(Bind, _coconut_match_to_0)  #73 (line in Coconut source)
                    _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    _coconut_match_check_1 = False  #73 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #73 (line in Coconut source)
                        if _coconut_match_temp_2:  #73 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)

                    if not _coconut_match_check_1:  #73 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #73 (line in Coconut source)
                        if not _coconut_match_temp_2:  #73 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #73 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_7) is not _coconut.tuple:  #73 (line in Coconut source)
                                raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #73 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_7) < 2:  #73 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #73 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #73 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_7[1], _coconut_sentinel)  #73 (line in Coconut source)
                            if (_coconut_match_temp_8 is not _coconut_sentinel) and (_coconut_match_temp_9 is not _coconut_sentinel):  #73 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_8  #73 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_9  #73 (line in Coconut source)
                                _coconut_match_check_1 = True  #73 (line in Coconut source)
                        if _coconut_match_check_1:  #73 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #73 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #73 (line in Coconut source)




        if _coconut_match_check_1:  #73 (line in Coconut source)
            try:  #74 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #74 (line in Coconut source)
            except _coconut.NameError:  #74 (line in Coconut source)
                _coconut_tre_check_0 = False  #74 (line in Coconut source)
            if _coconut_tre_check_0:  #74 (line in Coconut source)
                (m, conts,) = (asMaybeT(inner), (cont, conts),)  #74 (line in Coconut source)
                continue  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asMaybeT(inner), (cont, conts))  #74 (line in Coconut source)

        result = m.action  #75 (line in Coconut source)
        if not conts:  #76 (line in Coconut source)
            return result  #77 (line in Coconut source)
        next_cont, rest = conts  #78 (line in Coconut source)
        _coconut_match_to_1 = result  #79 (line in Coconut source)
        _coconut_match_check_2 = False  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_temp_10 = False  # type: _coconut.bool  #79 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_temp_13 = False  # type: _coconut.bool  #79 (line in Coconut source)
            a = _coconut_sentinel  #79 (line in Coconut source)
        _coconut_match_temp_14 = Pure  #79 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_14)):  #79 (line in Coconut source)
            _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #79 (line in Coconut source)
            _coconut_match_check_2 = True  #79 (line in Coconut source)
        if _coconut_match_check_2:  #79 (line in Coconut source)
            _coconut_match_check_2 = False  #79 (line in Coconut source)
            if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                if _coconut_match_temp_15:  #79 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_to_1  #79 (line in Coconut source)
                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16  #79 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_match_temp_16, _coconut_all_fields)  #79 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_17) >= 1:  #79 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #79 (line in Coconut source)
                        _coconut_match_temp_19 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_16, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #79 (line in Coconut source)
                        if _coconut_match_temp_19:  #79 (line in Coconut source)
                            _coconut_match_temp_20 = Just  #79 (line in Coconut source)
                            if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_20)):  #79 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #79 (line in Coconut source)
                                _coconut_match_check_2 = True  #79 (line in Coconut source)
                if _coconut_match_check_2:  #79 (line in Coconut source)
                    _coconut_match_check_2 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                        if _coconut_match_temp_21:  #79 (line in Coconut source)
                            if TYPE_CHECKING:  #79 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_18  #79 (line in Coconut source)
                            else:  #79 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_match_temp_18, _coconut_all_fields)  #79 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_22) >= 1:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_22[0]  #79 (line in Coconut source)
                                _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 1  #79 (line in Coconut source)
                                if _coconut_match_temp_23:  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                        if _coconut_match_check_2:  #79 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                a = _coconut_match_set_name_a  #79 (line in Coconut source)

                    if not _coconut_match_check_2:  #79 (line in Coconut source)
                        if not _coconut_match_temp_21:  #79 (line in Coconut source)
                            if TYPE_CHECKING:  #79 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_18, Just)  #79 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_self_match(Just, _coconut_match_temp_18)  #79 (line in Coconut source)
                            else:  #79 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_self_match(Just, _coconut_match_temp_18)  #79 (line in Coconut source)
                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                        if _coconut_match_check_2:  #79 (line in Coconut source)
                            _coconut_match_check_2 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                if _coconut_match_temp_24:  #79 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_18  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #79 (line in Coconut source)

                            if not _coconut_match_check_2:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                if not _coconut_match_temp_24:  #79 (line in Coconut source)
                                    _coconut_match_temp_25 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_25) is not _coconut.tuple:  #79 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #79 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_25) < 1:  #79 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #79 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_18, _coconut_match_temp_25[0], _coconut_sentinel)  #79 (line in Coconut source)
                                    if _coconut_match_temp_26 is not _coconut_sentinel:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_26  #79 (line in Coconut source)
                                        _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #79 (line in Coconut source)





            if not _coconut_match_check_2:  #79 (line in Coconut source)
                if not _coconut_match_temp_15:  #79 (line in Coconut source)
                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #79 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_self_match(Pure, _coconut_match_to_1)  #79 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_self_match(Pure, _coconut_match_to_1)  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                if _coconut_match_check_2:  #79 (line in Coconut source)
                    _coconut_match_check_2 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        if _coconut_match_temp_10:  #79 (line in Coconut source)
                            _coconut_match_temp_27 = Just  #79 (line in Coconut source)
                            if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_27)):  #79 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_match_temp_27, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_27)  #79 (line in Coconut source)
                                _coconut_match_check_2 = True  #79 (line in Coconut source)
                        if _coconut_match_check_2:  #79 (line in Coconut source)
                            _coconut_match_check_2 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                if _coconut_match_temp_28:  #79 (line in Coconut source)
                                    if TYPE_CHECKING:  #79 (line in Coconut source)
                                        _coconut_match_temp_29 = _coconut_match_to_1  #79 (line in Coconut source)
                                    else:  #79 (line in Coconut source)
                                        _coconut_match_temp_29 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #79 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_29) >= 1:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_29[0]  #79 (line in Coconut source)
                                        _coconut_match_temp_30 = (_coconut.len(_coconut_match_temp_29) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_29) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_29[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_29) == 1  #79 (line in Coconut source)
                                        if _coconut_match_temp_30:  #79 (line in Coconut source)
                                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #79 (line in Coconut source)

                            if not _coconut_match_check_2:  #79 (line in Coconut source)
                                if not _coconut_match_temp_28:  #79 (line in Coconut source)
                                    if TYPE_CHECKING:  #79 (line in Coconut source)
                                        assert _coconut.isinstance(_coconut_match_to_1, Just)  #79 (line in Coconut source)
                                        _coconut_match_temp_31 = _coconut_self_match(Just, _coconut_match_to_1)  #79 (line in Coconut source)
                                    else:  #79 (line in Coconut source)
                                        _coconut_match_temp_31 = _coconut_self_match(Just, _coconut_match_to_1)  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    _coconut_match_check_2 = False  #79 (line in Coconut source)
                                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                        if _coconut_match_temp_31:  #79 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_to_1  #79 (line in Coconut source)
                                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                                        if _coconut_match_check_2:  #79 (line in Coconut source)
                                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                                a = _coconut_match_set_name_a  #79 (line in Coconut source)

                                    if not _coconut_match_check_2:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                        if not _coconut_match_temp_31:  #79 (line in Coconut source)
                                            _coconut_match_temp_32 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                                            if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #79 (line in Coconut source)
                                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #79 (line in Coconut source)
                                            if _coconut.len(_coconut_match_temp_32) < 1:  #79 (line in Coconut source)
                                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #79 (line in Coconut source)
                                            _coconut_match_temp_33 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_32[0], _coconut_sentinel)  #79 (line in Coconut source)
                                            if _coconut_match_temp_33 is not _coconut_sentinel:  #79 (line in Coconut source)
                                                _coconut_match_set_name_a = _coconut_match_temp_33  #79 (line in Coconut source)
                                                _coconut_match_check_2 = True  #79 (line in Coconut source)
                                        if _coconut_match_check_2:  #79 (line in Coconut source)
                                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                                a = _coconut_match_set_name_a  #79 (line in Coconut source)





                    if not _coconut_match_check_2:  #79 (line in Coconut source)
                        if not _coconut_match_temp_10:  #79 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_34) is not _coconut.tuple:  #79 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #79 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_34) < 1:  #79 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #79 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_34[0], _coconut_sentinel)  #79 (line in Coconut source)
                            if _coconut_match_temp_11 is not _coconut_sentinel:  #79 (line in Coconut source)
                                _coconut_match_temp_35 = Just  #79 (line in Coconut source)
                                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, _coconut_match_temp_35)):  #79 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_35, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_35)  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                        if _coconut_match_check_2:  #79 (line in Coconut source)
                            _coconut_match_check_2 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                if _coconut_match_temp_12:  #79 (line in Coconut source)
                                    if TYPE_CHECKING:  #79 (line in Coconut source)
                                        _coconut_match_temp_36 = _coconut_match_temp_11  #79 (line in Coconut source)
                                    else:  #79 (line in Coconut source)
                                        _coconut_match_temp_36 = _coconut_tuple_getitem(_coconut_match_temp_11, _coconut_all_fields)  #79 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_36) >= 1:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_36[0]  #79 (line in Coconut source)
                                        _coconut_match_temp_37 = (_coconut.len(_coconut_match_temp_36) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_36) <= _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {}) and _coconut_match_temp_36[i] == _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_11, "__match_args__") else _coconut.len(_coconut_match_temp_36) == 1  #79 (line in Coconut source)
                                        if _coconut_match_temp_37:  #79 (line in Coconut source)
                                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                        a = _coconut_match_set_name_a  #79 (line in Coconut source)

                            if not _coconut_match_check_2:  #79 (line in Coconut source)
                                if not _coconut_match_temp_12:  #79 (line in Coconut source)
                                    if TYPE_CHECKING:  #79 (line in Coconut source)
                                        assert _coconut.isinstance(_coconut_match_temp_11, Just)  #79 (line in Coconut source)
                                        _coconut_match_temp_13 = _coconut_self_match(Just, _coconut_match_temp_11)  #79 (line in Coconut source)
                                    else:  #79 (line in Coconut source)
                                        _coconut_match_temp_13 = _coconut_self_match(Just, _coconut_match_temp_11)  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                                if _coconut_match_check_2:  #79 (line in Coconut source)
                                    _coconut_match_check_2 = False  #79 (line in Coconut source)
                                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                        if _coconut_match_temp_13:  #79 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_11  #79 (line in Coconut source)
                                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                                        if _coconut_match_check_2:  #79 (line in Coconut source)
                                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                                a = _coconut_match_set_name_a  #79 (line in Coconut source)

                                    if not _coconut_match_check_2:  #79 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                                        if not _coconut_match_temp_13:  #79 (line in Coconut source)
                                            _coconut_match_temp_38 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                                            if _coconut_type(_coconut_match_temp_38) is not _coconut.tuple:  #79 (line in Coconut source)
                                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #79 (line in Coconut source)
                                            if _coconut.len(_coconut_match_temp_38) < 1:  #79 (line in Coconut source)
                                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_38),))  #79 (line in Coconut source)
                                            _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_11, _coconut_match_temp_38[0], _coconut_sentinel)  #79 (line in Coconut source)
                                            if _coconut_match_temp_39 is not _coconut_sentinel:  #79 (line in Coconut source)
                                                _coconut_match_set_name_a = _coconut_match_temp_39  #79 (line in Coconut source)
                                                _coconut_match_check_2 = True  #79 (line in Coconut source)
                                        if _coconut_match_check_2:  #79 (line in Coconut source)
                                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                                a = _coconut_match_set_name_a  #79 (line in Coconut source)








        if _coconut_match_check_2:  #79 (line in Coconut source)
            try:  #80 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #80 (line in Coconut source)
            except _coconut.NameError:  #80 (line in Coconut source)
                _coconut_tre_check_0 = False  #80 (line in Coconut source)
            if _coconut_tre_check_0:  #80 (line in Coconut source)
                (m, conts,) = (asMaybeT(next_cont(a)), rest,)  #80 (line in Coconut source)
                continue  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asMaybeT(next_cont(a)), rest)  #80 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda ma: _continue(ma, next_cont, rest)))  #81 (line in Coconut source)
        return None  #72 (line in Coconut source)


_coconut_recursive_func_0 = _run  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #72 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def runMaybeT(m: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    runMaybeT :: MaybeT m a -> m (Maybe a)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asMaybeT(m), ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeT)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def hoistMaybe(m: Maybe[T.Any]) -> MaybeT:  #91 (line in Coconut source)
    """
    hoistMaybe :: Applicative m => Maybe b -> MaybeT m b
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(MaybeT)(pure(m))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistMaybe)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def mapMaybeT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> MaybeT:  #98 (line in Coconut source)
    """
    mapMaybeT :: (m (Maybe a) -> n (Maybe b)) -> MaybeT m a -> MaybeT n b
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(MaybeT)(func(runMaybeT(m)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeT)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def maybeToExceptT(err: T.Any, m: T.Any) -> T.Any:  #105 (line in Coconut source)
    """
    maybeToExceptT :: Functor m => e -> MaybeT m a -> ExceptT e m a
    """  #108 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import ExceptT  #109 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(fmap(lambda ma: Right(ma.x) if (isinstance)(ma, Just) else Left(err), runMaybeT(m)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToExceptT)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def exceptToMaybeT(m: T.Any) -> MaybeT:  #113 (line in Coconut source)
    """
    exceptToMaybeT :: Functor m => ExceptT e m a -> MaybeT m a
    """  #116 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #117 (line in Coconut source)
    return _coconut_tail_call_of(MaybeT)(fmap(lambda ea: Just(ea.x) if (isinstance)(ea, Right) else nothing, runExceptT(m)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptToMaybeT)  #113 (line in Coconut source)


__all__ = ["MaybeT", "asMaybeT", "runMaybeT", "hoistMaybe", "mapMaybeT", "maybeToExceptT", "exceptToMaybeT"]  #121 (line in Coconut source)
