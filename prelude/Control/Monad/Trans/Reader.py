#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2de4cbc9

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Reader.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Reader: the ReaderT monad transformer, which adds a
read-only environment to an inner monad.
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

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class ReaderT(_coconut.collections.namedtuple("ReaderT", ('action',)), Monadic[T.Any]):  #12 (line in Coconut source)
    """
    newtype ReaderT r m a = ReaderT {runReaderT :: r -> m a}
    -- binds are run by a loop, so long chains of binds run in constant
    --  stack space when the inner monad is pure or stack-safe itself
    """  #17 (line in Coconut source)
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

    @staticmethod  #18 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def __pure__(x: T.Any) -> ReaderT:  #19 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda _: pure(x))  #19 (line in Coconut source)


    @_coconut_tco  #21 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ReaderT:  #21 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ReaderT(lambda _: pure(func(a))))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __bind__(self, func: T.Any) -> ReaderT:  #23 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(Bind(self, func))  #23 (line in Coconut source)


    @staticmethod  #25 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def __fail__(msg: str) -> ReaderT:  #26 (line in Coconut source)
        from prelude.base.classes import fail  #27 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda _: fail(msg))  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def __empty__() -> ReaderT:  #31 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda _: empty)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __alt__(self, other: ReaderT) -> ReaderT:  #33 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda r: alt(runReaderT(self, r), runReaderT(other, r)))  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __lift__(m: T.Any) -> ReaderT:  #36 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda _: m)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ReaderT:  #39 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT.__lift__)(liftIO(io))  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> ReaderT:  #41 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #42 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda r: catchError(runReaderT(self, r), lambda e: runReaderT(handler(e), r)))  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __reader__(func: T.Any) -> ReaderT:  #46 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda r: pure(func(r)))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __local__(self, func: T.Any) -> ReaderT:  #48 (line in Coconut source)
        return _coconut_tail_call_of(local)(func, self)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __listen__(self) -> ReaderT:  #50 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import listen  #51 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda r: listen(runReaderT(self, r)))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __pass__(self) -> ReaderT:  #54 (line in Coconut source)
        from prelude.Control.Monad.Writer.Class import pass_  #55 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda r: pass_(runReaderT(self, r)))  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<ReaderT>"  #58 (line in Coconut source)



_nullReaderT: ReaderT = ReaderT(lambda _: pure(None))  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def asReaderT(m: T.Any) -> ReaderT:  #64 (line in Coconut source)
    """
    asReaderT :: ReaderT r m a -> ReaderT r m a
    -- resolves placeholders like pure(x) and lift(m) to ReaderT
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullReaderT)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asReaderT)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _run(m: ReaderT, env: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #72 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_match_to_0 = m.action  #73 (line in Coconut source)
        _coconut_match_check_0 = False  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
            inner = _coconut_sentinel  #73 (line in Coconut source)
            cont = _coconut_sentinel  #73 (line in Coconut source)
        _coconut_match_temp_1 = Bind  #73 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_1)):  #73 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #73 (line in Coconut source)
            _coconut_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_check_0 = False  #73 (line in Coconut source)
            if not _coconut_match_check_0 and not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_temp_2:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_to_0  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #73 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 2:  #73 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_3[1]  #73 (line in Coconut source)
                        _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 2  #73 (line in Coconut source)
                        if _coconut_match_temp_4:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #73 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #73 (line in Coconut source)
                if not _coconut_match_temp_2:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_0, Bind)  #73 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Bind, _coconut_match_to_0)  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Bind, _coconut_match_to_0)  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #73 (line in Coconut source)
                        if _coconut_match_temp_0:  #73 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)

                    if not _coconut_match_check_0:  #73 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #73 (line in Coconut source)
                        if not _coconut_match_temp_0:  #73 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #73 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #73 (line in Coconut source)
                                raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #73 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 2:  #73 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #73 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #73 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[1], _coconut_sentinel)  #73 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #73 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_6  #73 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_7  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                        if _coconut_match_check_0:  #73 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #73 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #73 (line in Coconut source)




        if _coconut_match_check_0:  #73 (line in Coconut source)
            try:  #74 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #74 (line in Coconut source)
            except _coconut.NameError:  #74 (line in Coconut source)
                _coconut_tre_check_0 = False  #74 (line in Coconut source)
            if _coconut_tre_check_0:  #74 (line in Coconut source)
                (m, env, conts,) = (asReaderT(inner), env, (cont, conts),)  #74 (line in Coconut source)
                continue  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(inner), env, (cont, conts))  #74 (line in Coconut source)

        result = m.action(env)  #75 (line in Coconut source)
        if not conts:  #76 (line in Coconut source)
            return result  #77 (line in Coconut source)
        next_cont, rest = conts  #78 (line in Coconut source)
        _coconut_match_to_1 = result  #79 (line in Coconut source)
        _coconut_match_check_1 = False  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_temp_8 = False  # type: _coconut.bool  #79 (line in Coconut source)
            a = _coconut_sentinel  #79 (line in Coconut source)
        _coconut_match_temp_9 = Pure  #79 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_9)):  #79 (line in Coconut source)
            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_9, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_9)  #79 (line in Coconut source)
            _coconut_match_check_1 = True  #79 (line in Coconut source)
        if _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_check_1 = False  #79 (line in Coconut source)
            if not _coconut_match_check_1 and not TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_temp_10:  #79 (line in Coconut source)
                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_to_1  #79 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #79 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_11) >= 1:  #79 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #79 (line in Coconut source)
                        _coconut_match_temp_12 = (_coconut.len(_coconut_match_temp_11) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_11) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_11[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_11) == 1  #79 (line in Coconut source)
                        if _coconut_match_temp_12:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                        a = _coconut_match_set_name_a  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #79 (line in Coconut source)
                if not _coconut_match_temp_10:  #79 (line in Coconut source)
                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #79 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Pure, _coconut_match_to_1)  #79 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Pure, _coconut_match_to_1)  #79 (line in Coconut source)
                    _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    _coconut_match_check_1 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                        if _coconut_match_temp_8:  #79 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_to_1  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                        if _coconut_match_check_1:  #79 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                a = _coconut_match_set_name_a  #79 (line in Coconut source)

                    if not _coconut_match_check_1:  #79 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #79 (line in Coconut source)
                        if not _coconut_match_temp_8:  #79 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_13) is not _coconut.tuple:  #79 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #79 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 1:  #79 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #79 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_13[0], _coconut_sentinel)  #79 (line in Coconut source)
                            if _coconut_match_temp_14 is not _coconut_sentinel:  #79 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_14  #79 (line in Coconut source)
                                _coconut_match_check_1 = True  #79 (line in Coconut source)
                        if _coconut_match_check_1:  #79 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #79 (line in Coconut source)
                                a = _coconut_match_set_name_a  #79 (line in Coconut source)




        if _coconut_match_check_1:  #79 (line in Coconut source)
            try:  #80 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #80 (line in Coconut source)
            except _coconut.NameError:  #80 (line in Coconut source)
                _coconut_tre_check_0 = False  #80 (line in Coconut source)
            if _coconut_tre_check_0:  #80 (line in Coconut source)
                (m, env, conts,) = (asReaderT(next_cont(a)), env, rest,)  #80 (line in Coconut source)
                continue  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(next_cont(a)), env, rest)  #80 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda a: _run(asReaderT(next_cont(a)), env, rest)))  #81 (line in Coconut source)
        return None  #72 (line in Coconut source)


_coconut_recursive_func_0 = _run  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #72 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def runReaderT(m: T.Any, env: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    runReaderT :: ReaderT r m a -> r -> m a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asReaderT(m), env, ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderT)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderT:  #91 (line in Coconut source)
    """
    reader :: Monad m => (r -> a) -> ReaderT r m a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda r: pure(func(r)))  #95 (line in Coconut source)


#: ask :: Monad m => ReaderT r m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #91 (line in Coconut source)


ask: ReaderT = ReaderT(lambda r: pure(r))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderT:  #102 (line in Coconut source)
    """
    asks :: Monad m => (r -> a) -> ReaderT r m a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(reader)(func)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #109 (line in Coconut source)
    """
    local :: (r -> r) -> ReaderT r m a -> ReaderT r m a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda r: runReaderT(m, func(r)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #109 (line in Coconut source)


withReaderT = local  #116 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def mapReaderT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #119 (line in Coconut source)
    """
    mapReaderT :: (m a -> n b) -> ReaderT r m a -> ReaderT r n b
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda r: func(runReaderT(m, r)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReaderT)  #119 (line in Coconut source)


__all__ = ["ReaderT", "asReaderT", "runReaderT", "reader", "ask", "asks", "local", "withReaderT", "mapReaderT"]  #126 (line in Coconut source)
