#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x551138a8

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Accum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Accum: the AccumT monad transformer, a writer that can
read what has been written so far (or a state that only grows): look gives
the history, and add appends to it.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)


class AccumT(_coconut.collections.namedtuple("AccumT", ('action',)), Monadic[T.Any]):  #13 (line in Coconut source)
    """
    newtype AccumT w m a = AccumT (w -> m (a, w))
    -- AccumT(func) wraps a function from the history to an inner monadic
    --  (result, what to add to the history) pair; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself (like IO)
    """  #20 (line in Coconut source)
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

    @staticmethod  #21 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def __pure__(x: T.Any) -> AccumT:  #22 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda _: pure((x, mempty)))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> AccumT:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: AccumT.__pure__(func(a)))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: T.Any) -> AccumT:  #26 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> AccumT:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda _: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __empty__() -> AccumT:  #34 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda _: empty)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __alt__(self, other: AccumT) -> AccumT:  #36 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda w: alt(runAccumT(self, w), runAccumT(other, w)))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __lift__(m: T.Any) -> AccumT:  #39 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda _: fmap(lambda a: (a, mempty), m))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __liftIO__(io: T.Any) -> AccumT:  #42 (line in Coconut source)
        return _coconut_tail_call_of(AccumT.__lift__)(liftIO(io))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __accum__(func: T.Any) -> AccumT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(_coconut_base_compose(func, (pure, 0, False)))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> AccumT:  #47 (line in Coconut source)
        from prelude.Control.Monad.Except import catchError  #48 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda w: catchError(runAccumT(self, w), lambda e: runAccumT(handler(e), w)))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __local__(self, func: T.Any) -> AccumT:  #51 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import local  #52 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(lambda w: local(func, runAccumT(self, w)))  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "<AccumT>"  #55 (line in Coconut source)



_nullAccumT: AccumT = AccumT.__pure__(None)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def asAccumT(m: T.Any) -> AccumT:  #61 (line in Coconut source)
    """
    asAccumT :: AccumT w m a -> AccumT w m a
    -- resolves placeholders like pure(x) and lift(m) to AccumT
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullAccumT)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAccumT)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _run(m: AccumT, history: T.Any, added: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #69 (line in Coconut source)
    while True:  #69 (line in Coconut source)
        _coconut_match_to_0 = m.action  #70 (line in Coconut source)
        _coconut_match_check_0 = False  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_temp_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
            inner = _coconut_sentinel  #70 (line in Coconut source)
            cont = _coconut_sentinel  #70 (line in Coconut source)
        _coconut_match_temp_1 = Bind  #70 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_1)):  #70 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #70 (line in Coconut source)
            _coconut_match_check_0 = True  #70 (line in Coconut source)
        if _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_check_0 = False  #70 (line in Coconut source)
            if not _coconut_match_check_0 and not TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut_match_temp_2:  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_to_0  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #70 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 2:  #70 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_3[1]  #70 (line in Coconut source)
                        _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 2  #70 (line in Coconut source)
                        if _coconut_match_temp_4:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #70 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #70 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if not _coconut_match_temp_2:  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_0, Bind)  #70 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Bind, _coconut_match_to_0)  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Bind, _coconut_match_to_0)  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #70 (line in Coconut source)
                        if _coconut_match_temp_0:  #70 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)

                    if not _coconut_match_check_0:  #70 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #70 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #70 (line in Coconut source)
                        if not _coconut_match_temp_0:  #70 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #70 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #70 (line in Coconut source)
                                raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #70 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 2:  #70 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #70 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #70 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[1], _coconut_sentinel)  #70 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #70 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_6  #70 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_7  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                        if _coconut_match_check_0:  #70 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #70 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #70 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #70 (line in Coconut source)




        if _coconut_match_check_0:  #70 (line in Coconut source)
            try:  #71 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #71 (line in Coconut source)
            except _coconut.NameError:  #71 (line in Coconut source)
                _coconut_tre_check_0 = False  #71 (line in Coconut source)
            if _coconut_tre_check_0:  #71 (line in Coconut source)
                (m, history, added, conts,) = (asAccumT(inner), history, added, (cont, conts),)  #71 (line in Coconut source)
                continue  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asAccumT(inner), history, added, (cont, conts))  #71 (line in Coconut source)

        result = m.action(history)  #72 (line in Coconut source)
        if not conts:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                @_coconut_mark_as_match  #74 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                    _coconut_match_check_1 = False  #74 (line in Coconut source)
                    _coconut_match_temp_8 = False  #74 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        a = _coconut_sentinel  #74 (line in Coconut source)
                        w = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #74 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #74 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #74 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #74 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_9[1]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_1 = True  #74 (line in Coconut source)
                    if _coconut_match_check_1:  #74 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #74 (line in Coconut source)
                            a = _coconut_match_set_name_a  #74 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #74 (line in Coconut source)
                            w = _coconut_match_set_name_w  #74 (line in Coconut source)
                    if _coconut_match_check_1 and (_coconut_match_temp_8):  #74 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, w)) => (a, mappend(added, w))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #74 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return fmap((def ((a, w)) => (a, mappend(added, w))), result)', _coconut_match_args)  #74 (line in Coconut source)
                    return (a, mappend(added, w))  #74 (line in Coconut source)

            return fmap((((lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #74 (line in Coconut source)
        next_cont, rest = conts  #75 (line in Coconut source)
        _coconut_match_to_1 = result  #76 (line in Coconut source)
        _coconut_match_check_2 = False  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_temp_10 = False  # type: _coconut.bool  #76 (line in Coconut source)
            a = _coconut_sentinel  #76 (line in Coconut source)
            w = _coconut_sentinel  #76 (line in Coconut source)
        _coconut_match_temp_11 = Pure  #76 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_11)):  #76 (line in Coconut source)
            _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #76 (line in Coconut source)
            _coconut_match_check_2 = True  #76 (line in Coconut source)
        _coconut_match_temp_13 = False  #76 (line in Coconut source)
        _coconut_match_temp_14 = False  #76 (line in Coconut source)
        if _coconut_match_check_2:  #76 (line in Coconut source)
            _coconut_match_check_2 = False  #76 (line in Coconut source)
            if not _coconut_match_check_2 and not TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_temp_15 = False  #76 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_temp_12:  #76 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_to_1  #76 (line in Coconut source)
                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_match_temp_16, _coconut_all_fields)  #76 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_17) >= 1:  #76 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #76 (line in Coconut source)
                        _coconut_match_temp_19 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_16, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #76 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_19):  #76 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)  #76 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_18[0]  #76 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_18[1]  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                if _coconut_match_check_2:  #76 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                        a = _coconut_match_set_name_a  #76 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #76 (line in Coconut source)
                        w = _coconut_match_set_name_w  #76 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_15):  #76 (line in Coconut source)
                    _coconut_match_temp_13 = True  #76 (line in Coconut source)

            if not _coconut_match_check_2:  #76 (line in Coconut source)
                if not _coconut_match_temp_12:  #76 (line in Coconut source)
                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #76 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_self_match(Pure, _coconut_match_to_1)  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_self_match(Pure, _coconut_match_to_1)  #76 (line in Coconut source)
                    _coconut_match_check_2 = True  #76 (line in Coconut source)
                _coconut_match_temp_20 = False  #76 (line in Coconut source)
                _coconut_match_temp_21 = False  #76 (line in Coconut source)
                if _coconut_match_check_2:  #76 (line in Coconut source)
                    _coconut_match_check_2 = False  #76 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #76 (line in Coconut source)
                        _coconut_match_temp_22 = False  #76 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_sentinel  #76 (line in Coconut source)
                        if (_coconut_match_temp_10) and ((_coconut.isinstance(_coconut_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2):  #76 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #76 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_to_1[0]  #76 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_to_1[1]  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                        if _coconut_match_check_2:  #76 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                                a = _coconut_match_set_name_a  #76 (line in Coconut source)
                            if _coconut_match_set_name_w is not _coconut_sentinel:  #76 (line in Coconut source)
                                w = _coconut_match_set_name_w  #76 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_22):  #76 (line in Coconut source)
                            _coconut_match_temp_20 = True  #76 (line in Coconut source)

                    if not _coconut_match_check_2:  #76 (line in Coconut source)
                        _coconut_match_temp_23 = False  #76 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_sentinel  #76 (line in Coconut source)
                        if not _coconut_match_temp_10:  #76 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #76 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_24) is not _coconut.tuple:  #76 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #76 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_24) < 1:  #76 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #76 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_24[0], _coconut_sentinel)  #76 (line in Coconut source)
                            if (_coconut_match_temp_25 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_25, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #76 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)  #76 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_25[0]  #76 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_25[1]  #76 (line in Coconut source)
                                _coconut_match_check_2 = True  #76 (line in Coconut source)
                        if _coconut_match_check_2:  #76 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                                a = _coconut_match_set_name_a  #76 (line in Coconut source)
                            if _coconut_match_set_name_w is not _coconut_sentinel:  #76 (line in Coconut source)
                                w = _coconut_match_set_name_w  #76 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_23):  #76 (line in Coconut source)
                            _coconut_match_temp_21 = True  #76 (line in Coconut source)


                if _coconut_match_check_2 and (_coconut_match_temp_20 or _coconut_match_temp_21):  #76 (line in Coconut source)
                    _coconut_match_temp_14 = True  #76 (line in Coconut source)


        if _coconut_match_check_2 and (_coconut_match_temp_13 or _coconut_match_temp_14):  #76 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
        if _coconut_match_check_2:  #76 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a)), mappend(history, w), mappend(added, w), rest)  #77 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        @_coconut_mark_as_match  #78 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
            _coconut_match_check_3 = False  #78 (line in Coconut source)
            _coconut_match_temp_26 = False  #78 (line in Coconut source)
            _coconut_match_set_name_a2 = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_w2 = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                a2 = _coconut_sentinel  #78 (line in Coconut source)
                w2 = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #78 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #78 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #78 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #78 (line in Coconut source)
                    _coconut_match_set_name_a2 = _coconut_match_temp_27[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_w2 = _coconut_match_temp_27[1]  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_3 = True  #78 (line in Coconut source)
            if _coconut_match_check_3:  #78 (line in Coconut source)
                if _coconut_match_set_name_a2 is not _coconut_sentinel:  #78 (line in Coconut source)
                    a2 = _coconut_match_set_name_a2  #78 (line in Coconut source)
                if _coconut_match_set_name_w2 is not _coconut_sentinel:  #78 (line in Coconut source)
                    w2 = _coconut_match_set_name_w2  #78 (line in Coconut source)
            if _coconut_match_check_3 and (_coconut_match_temp_26):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, w2)) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
            if _coconut_match_check_3 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a2, w2)) =>', _coconut_match_args)  #78 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a2)), mappend(history, w2), mappend(added, w2), rest)  #78 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_1))  #78 (line in Coconut source)
        return None  #69 (line in Coconut source)


_coconut_recursive_func_0 = _run  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #69 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def runAccumT(m: T.Any, w: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    runAccumT :: AccumT w m a -> w -> m (a, w)
    -- given the initial history, the result and what was added to it
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asAccumT(m), w, mempty, ())  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccumT)  #82 (line in Coconut source)


def execAccumT(m: T.Any, w: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    execAccumT :: Monad m => AccumT w m a -> w -> m w
    """  #93 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((1)), runAccumT(m, w))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccumT)  #90 (line in Coconut source)


def evalAccumT(m: T.Any, w: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    evalAccumT :: (Monad m, Monoid w) => AccumT w m a -> w -> m a
    """  #100 (line in Coconut source)
    return fmap(_coconut.operator.itemgetter((0)), runAccumT(m, w))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccumT)  #97 (line in Coconut source)


def runAccum(m: T.Any, w: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #104 (line in Coconut source)
    """
    runAccum :: Accum w a -> w -> (a, w)
    """  #107 (line in Coconut source)
    return runAccumT(m, w).val  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccum)  #104 (line in Coconut source)


def execAccum(m: T.Any, w: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    execAccum :: Accum w a -> w -> w
    """  #114 (line in Coconut source)
    return runAccum(m, w)[1]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccum)  #111 (line in Coconut source)


def evalAccum(m: T.Any, w: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    evalAccum :: Monoid w => Accum w a -> w -> a
    """  #121 (line in Coconut source)
    return runAccum(m, w)[0]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccum)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def mapAccumT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> AccumT:  #125 (line in Coconut source)
    """
    mapAccumT :: (m (a, w) -> n (b, w)) -> AccumT w m a -> AccumT w n b
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(lambda w: func(runAccumT(m, w)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumT)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def accum(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> AccumT:  #132 (line in Coconut source)
    """
    accum :: Monad m => (w -> (a, w)) -> AccumT w m a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(_coconut_base_compose(func, (pure, 0, False)))  #136 (line in Coconut source)


#: look :: (Monoid w, Monad m) => AccumT w m w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #132 (line in Coconut source)


look: AccumT = AccumT(lambda w: pure((w, mempty)))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def looks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> AccumT:  #143 (line in Coconut source)
    """
    looks :: (Monoid w, Monad m) => (w -> a) -> AccumT w m a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(lambda w: pure((func(w), mempty)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def add(w: T.Any) -> AccumT:  #150 (line in Coconut source)
    """
    add :: Monad m => w -> AccumT w m ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(lambda _: pure(((), w)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def readerToAccumT(m: T.Any) -> AccumT:  #157 (line in Coconut source)
    """
    readerToAccumT :: (Functor m, Monoid w) => ReaderT w m a -> AccumT w m a
    """  #160 (line in Coconut source)
    from prelude.Control.Monad.Trans.Reader import runReaderT  #161 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(lambda w: fmap(lambda a: (a, mempty), runReaderT(m, w)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerToAccumT)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def writerToAccumT(m: T.Any) -> AccumT:  #165 (line in Coconut source)
    """
    writerToAccumT :: WriterT w m a -> AccumT w m a
    """  #168 (line in Coconut source)
    from prelude.Control.Monad.Trans.Writer import runWriterT  #169 (line in Coconut source)
    return _coconut_tail_call_of(AccumT)(lambda _: runWriterT(m))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToAccumT)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def accumToStateT(m: T.Any) -> T.Any:  #173 (line in Coconut source)
    """
    accumToStateT :: (Functor m, Monoid s) => AccumT s m a -> StateT s m a
    """  #176 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #177 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #178 (line in Coconut source)
        else:  #178 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #178 (line in Coconut source)
            except _coconut.NameError: pass  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #178 (line in Coconut source)
        else:  #178 (line in Coconut source)
            @_coconut_mark_as_match  #178 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
                _coconut_match_check_4 = False  #178 (line in Coconut source)
                _coconut_match_temp_28 = False  #178 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    a = _coconut_sentinel  #178 (line in Coconut source)
                    w = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #178 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #178 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #178 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
                if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #178 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #178 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_29[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_29[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_4 = True  #178 (line in Coconut source)
                if _coconut_match_check_4:  #178 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #178 (line in Coconut source)
                        a = _coconut_match_set_name_a  #178 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #178 (line in Coconut source)
                        w = _coconut_match_set_name_w  #178 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_28):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'StateT(s => fmap((def ((a, w)) => (a, mappend(s, w))), runAccumT(m, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
                if _coconut_match_check_4 is False:  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('StateT(s => fmap((def ((a, w)) => (a, mappend(s, w))), runAccumT(m, s)))', _coconut_match_args)  #178 (line in Coconut source)
                return (a, mappend(s, w))  #178 (line in Coconut source)

        return _coconut_lambda_2  #178 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: fmap((((lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, ))))), runAccumT(m, s)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumToStateT)  #173 (line in Coconut source)


__all__ = ["AccumT", "asAccumT", "runAccumT", "execAccumT", "evalAccumT", "runAccum", "execAccum", "evalAccum", "mapAccumT", "accum", "look", "looks", "add", "readerToAccumT", "writerToAccumT", "accumToStateT"]  #181 (line in Coconut source)
