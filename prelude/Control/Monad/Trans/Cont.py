#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xecf9ff8f

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Cont.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Cont: the continuation monad transformer ContT, with
callCC and delimited continuations (reset/shift).

Cont r a is ContT over the identity monad: its continuations return plain
values, so Cont and ContT share one implementation here.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import Pure  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)


class ContT(_coconut.collections.namedtuple("ContT", ('action',)), Monadic[T.Any]):  #15 (line in Coconut source)
    """
    newtype ContT r m a = ContT {runContT :: (a -> m r) -> m r}
    -- ContT(func) wraps a function that takes the rest of the computation
    --  (the continuation) and produces the final result; binds are run by
    --  a loop, so long chains run in constant stack space
    """  #21 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('action',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> ContT:  #23 (line in Coconut source)
        return _coconut_tail_call_of(ContT)(Pure(x))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ContT:  #25 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ContT(Pure(func(a))))  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __bind__(self, func: T.Any) -> ContT:  #27 (line in Coconut source)
        return _coconut_tail_call_of(ContT)(Bind(self, func))  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __lift__(m: T.Any) -> ContT:  #30 (line in Coconut source)
        return _coconut_tail_call_of(ContT)(lambda k: (bind)(m, k))  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ContT:  #33 (line in Coconut source)
        return _coconut_tail_call_of(ContT.__lift__)(liftIO(io))  #33 (line in Coconut source)


    def __repr__(self) -> str:  #35 (line in Coconut source)
        return "<ContT>"  #35 (line in Coconut source)



Cont = ContT  #38 (line in Coconut source)

_nullContT: ContT = ContT(Pure(None))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def asContT(m: T.Any) -> ContT:  #43 (line in Coconut source)
    """
    asContT :: ContT r m a -> ContT r m a
    -- resolves placeholders like pure(x) and lift(m) to ContT
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullContT)  #48 (line in Coconut source)


# Continuations are objects whose apply method makes a tail call, which
#  Coconut's tail call optimization follows (it doesn't follow partials or
#  closures), so running a chain of binds doesn't grow the stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asContT)  #43 (line in Coconut source)


class _Then(_coconut.collections.namedtuple("_Then", ('func', 'k'))):  #56 (line in Coconut source)
    """The continuation a => runContT(func(a), k)."""  #57 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('func', 'k')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, k,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asContT(self.func(a)), self.k)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(self.apply)(a)  #61 (line in Coconut source)



class _Final(_coconut.collections.namedtuple("_Final", ('func',))):  #64 (line in Coconut source)
    """The continuation a user passed to runContT."""  #65 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('func',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #69 (line in Coconut source)



@_coconut_tco  #72 (line in Coconut source)
def _run(m: ContT, k: T.Any) -> T.Any:  #72 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_match_to_0 = m.action  #73 (line in Coconut source)
        _coconut_match_check_0 = False  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
            inner = _coconut_sentinel  #73 (line in Coconut source)
            func = _coconut_sentinel  #73 (line in Coconut source)
        _coconut_match_temp_1 = Bind  #73 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_1)):  #73 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #73 (line in Coconut source)
            _coconut_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_check_0 = False  #73 (line in Coconut source)
            if not _coconut_match_check_0 and not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_temp_2:  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_to_0  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #73 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 2:  #73 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3[1]  #73 (line in Coconut source)
                        _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 2  #73 (line in Coconut source)
                        if _coconut_match_temp_4:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #73 (line in Coconut source)
                        func = _coconut_match_set_name_func  #73 (line in Coconut source)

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
                        _coconut_match_set_name_func = _coconut_sentinel  #73 (line in Coconut source)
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
                                _coconut_match_set_name_func = _coconut_match_temp_7  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                        if _coconut_match_check_0:  #73 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #73 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #73 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #73 (line in Coconut source)
                                func = _coconut_match_set_name_func  #73 (line in Coconut source)




        if _coconut_match_check_0:  #73 (line in Coconut source)
            try:  #74 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #74 (line in Coconut source)
            except _coconut.NameError:  #74 (line in Coconut source)
                _coconut_tre_check_0 = False  #74 (line in Coconut source)
            if _coconut_tre_check_0:  #74 (line in Coconut source)
                (m, k,) = (asContT(inner), _Then(func, k),)  #74 (line in Coconut source)
                continue  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asContT(inner), _Then(func, k))  #74 (line in Coconut source)

        _coconut_match_to_1 = m.action  #75 (line in Coconut source)
        _coconut_match_check_1 = False  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_temp_8 = False  # type: _coconut.bool  #75 (line in Coconut source)
            a = _coconut_sentinel  #75 (line in Coconut source)
        _coconut_match_temp_9 = Pure  #75 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_1, _coconut_match_temp_9)):  #75 (line in Coconut source)
            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_9, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_9)  #75 (line in Coconut source)
            _coconut_match_check_1 = True  #75 (line in Coconut source)
        if _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_check_1 = False  #75 (line in Coconut source)
            if not _coconut_match_check_1 and not TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_temp_10:  #75 (line in Coconut source)
                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_to_1  #75 (line in Coconut source)
                    else:  #75 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #75 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_11) >= 1:  #75 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #75 (line in Coconut source)
                        _coconut_match_temp_12 = (_coconut.len(_coconut_match_temp_11) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_11) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_11[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_11) == 1  #75 (line in Coconut source)
                        if _coconut_match_temp_12:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
                if _coconut_match_check_1:  #75 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                        a = _coconut_match_set_name_a  #75 (line in Coconut source)

            if not _coconut_match_check_1:  #75 (line in Coconut source)
                if not _coconut_match_temp_10:  #75 (line in Coconut source)
                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_match_to_1, Pure)  #75 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Pure, _coconut_match_to_1)  #75 (line in Coconut source)
                    else:  #75 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_self_match(Pure, _coconut_match_to_1)  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
                if _coconut_match_check_1:  #75 (line in Coconut source)
                    _coconut_match_check_1 = False  #75 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #75 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                        if _coconut_match_temp_8:  #75 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_to_1  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
                        if _coconut_match_check_1:  #75 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                                a = _coconut_match_set_name_a  #75 (line in Coconut source)

                    if not _coconut_match_check_1:  #75 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                        if not _coconut_match_temp_8:  #75 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #75 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_13) is not _coconut.tuple:  #75 (line in Coconut source)
                                raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #75 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 1:  #75 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #75 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_13[0], _coconut_sentinel)  #75 (line in Coconut source)
                            if _coconut_match_temp_14 is not _coconut_sentinel:  #75 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_14  #75 (line in Coconut source)
                                _coconut_match_check_1 = True  #75 (line in Coconut source)
                        if _coconut_match_check_1:  #75 (line in Coconut source)
                            if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                                a = _coconut_match_set_name_a  #75 (line in Coconut source)




        if _coconut_match_check_1:  #75 (line in Coconut source)
            return _coconut_tail_call_of(k.apply)(a)  #76 (line in Coconut source)
        return _coconut_tail_call_of(m.action)(k)  #77 (line in Coconut source)
        return None  #72 (line in Coconut source)


_coconut_recursive_func_0 = _run  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _as_cont(k: T.Any) -> T.Any:  #80 (line in Coconut source)
    if (isinstance)(k, (_Then, _Final)):  #81 (line in Coconut source)
        return k  #81 (line in Coconut source)
    return _coconut_tail_call_of(_Final)(k)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_cont)  #80 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def runContT(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #84 (line in Coconut source)
    """
    runContT :: ContT r m a -> (a -> m r) -> m r
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asContT(m), _as_cont(k))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runContT)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def evalContT(m: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    evalContT :: Monad m => ContT r m r -> m r
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, pure)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalContT)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def cont(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #98 (line in Coconut source)
    """
    cont :: ((a -> r) -> r) -> Cont r a
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(func)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cont)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def runCont(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #105 (line in Coconut source)
    """
    runCont :: Cont r a -> (a -> r) -> r
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, k)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCont)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def evalCont(m: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    evalCont :: Cont r r -> r
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, ident)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalCont)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def mapContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #119 (line in Coconut source)
    """
    mapContT :: (m r -> m r) -> ContT r m a -> ContT r m a
    -- applies func to the final result
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: func(runContT(m, k)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContT)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def withContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #127 (line in Coconut source)
    """
    withContT :: ((b -> m r) -> (a -> m r)) -> ContT r m a -> ContT r m b
    -- transforms the continuation passed to m
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: runContT(m, func(k)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withContT)  #127 (line in Coconut source)


mapCont = mapContT  #135 (line in Coconut source)
withCont = withContT  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def callCC(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], ContT]], T.Any]) -> ContT:  #139 (line in Coconut source)
    """
    callCC :: ((a -> ContT r m b) -> ContT r m a) -> ContT r m a
    -- call with current continuation: func gets an escape function, and
    --  calling escape(x) makes the whole callCC(...) return x at once
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: runContT(func(lambda a: ContT(lambda _: k(a))), k))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCC)  #139 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def resetT(m: T.Any) -> ContT:  #148 (line in Coconut source)
    """
    resetT :: Monad m => ContT r m r -> ContT r' m r
    -- delimits the continuations captured by shiftT inside m
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: (bind)(evalContT(m), k))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetT)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def shiftT(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #156 (line in Coconut source)
    """
    shiftT :: Monad m => ((a -> m r) -> ContT r m r) -> ContT r m a
    -- captures the continuation up to the nearest resetT as a function
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: evalContT(func(k)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftT)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def reset(m: T.Any) -> ContT:  #164 (line in Coconut source)
    """
    reset :: Cont r r -> Cont r' r
    -- delimits the continuations captured by shift inside m
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: k(evalCont(m)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def shift(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #172 (line in Coconut source)
    """
    shift :: ((a -> r) -> Cont r r) -> Cont r a
    -- captures the continuation up to the nearest reset as a function
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: evalCont(func(k)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #172 (line in Coconut source)


__all__ = ["ContT", "Cont", "asContT", "runContT", "evalContT", "cont", "runCont", "evalCont", "mapContT", "withContT", "mapCont", "withCont", "callCC", "resetT", "shiftT", "reset", "shift"]  #180 (line in Coconut source)
