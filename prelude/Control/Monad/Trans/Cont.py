#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6525aa41

# Compiled with Coconut version 3.4.0-post_dev141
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import asActionOf  #11 (line in Coconut source)
from prelude.base.classes import Pure  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #13 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #14 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_ContT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('action',)  #17 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ContT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def action(self) -> 'T.Any':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_ContT(_coconut.NamedTuple("ContT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class ContT(_coconut_data_fields_ContT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    newtype ContT r m a = ContT {runContT :: (a -> m r) -> m r}
    -- ContT(func) wraps a function that takes the rest of the computation
    --  (the continuation) and produces the final result; binds are run by
    --  a loop, so long chains run in constant stack space
    """  #23 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('action',)  #17 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        action: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #17 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #17 (line in Coconut source)
        __iter_getitem__ = None  #17 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ContT[T.Any, T.Any, _coconut_typevar_B_0]:  #25 (line in Coconut source)
        return ContT(Pure(x))  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __fmap__(self,  #27 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ContT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #27 (line in Coconut source)
            lambda a: ContT(Pure(func(a))))  #28 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ContT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ContT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #31 (line in Coconut source)
        return ContT(Bind(self, func))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __lift__(m: T.Any) -> ContT:  #37 (line in Coconut source)
        return ContT(_Lifted(m))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ContT:  #40 (line in Coconut source)
        return _coconut_tail_call_of(ContT.__lift__)(liftIO(io))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __callCC__(func: T.Any) -> ContT:  #43 (line in Coconut source)
        return _coconut_tail_call_of(callCC)(func)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __local__(self, func: T.Any) -> ContT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(liftLocal)(ask, local, func, self)  #45 (line in Coconut source)


    def __repr__(self) -> str:  #47 (line in Coconut source)
        return "<ContT>"  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #47 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    Cont = _coconut.TypeAliasType("Cont", 'ContT[_coconut_typevar_R_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_R_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Cont = _coconut_type_alias('Cont', 'ContT[_coconut_typevar_R_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_R_1, _coconut_typevar_A_1,))  #50 (line in Coconut source)


_nullContT: ContT = ContT(Pure(None))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def asContT(m: T.Any) -> ContT:  #55 (line in Coconut source)
    """
    asContT :: ContT r m a -> ContT r m a
    -- resolves placeholders like pure(x) and lift(m) to ContT
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullContT)  #60 (line in Coconut source)


# Continuations are objects whose apply method makes a tail call, which
#  Coconut's tail call optimization follows (it doesn't follow partials or
#  closures), so running a chain of binds doesn't grow the stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asContT)  #55 (line in Coconut source)


class _Then(_coconut.collections.namedtuple("_Then", ('func', 'k'))):  #68 (line in Coconut source)
    """The continuation a => runContT(func(a), k)."""  #69 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('func', 'k')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, k,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    @_coconut_tco  #71 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asContT(self.func(a)), self.k)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #73 (line in Coconut source)
        return _coconut_tail_call_of(self.apply)(a)  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'k'))  #73 (line in Coconut source)

class _Final(_coconut.collections.namedtuple("_Final", ('func',))):  #76 (line in Coconut source)
    """The continuation a user passed to runContT."""  #77 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('func',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #79 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #81 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #81 (line in Coconut source)


    # What a ContT can hold instead of a function, for _run to interpret (since
    #  what a function calls can't be a tail call of _run's):



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #81 (line in Coconut source)

class _Lifted(_coconut.collections.namedtuple("_Lifted", ('m',))):  #88 (line in Coconut source)
    """An action in the inner monad."""  #89 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('m',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class _CallCC(_coconut.collections.namedtuple("_CallCC", ('func',))):  #92 (line in Coconut source)
    """callCC(func)."""  #93 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('func',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class _Escape(_coconut.collections.namedtuple("_Escape", ('cont', 'a'))):  #96 (line in Coconut source)
    """Runs the rest of the computation from a callCC, ignoring what comes next."""  #97 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('cont', 'a')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont, a,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def _run(m: ContT, k: T.Any) -> T.Any:  #100 (line in Coconut source)
    while True:  #100 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #101 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #102 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #102 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #102 (line in Coconut source)
            inner = _coconut.unmatched  #102 (line in Coconut source)
            func = _coconut.unmatched  #102 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #102 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #102 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #102 (line in Coconut source)
                _coconut_case_match_check_0 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_0:  #102 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #102 (line in Coconut source)
            func = _coconut_match_set_name_func  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
            try:  #103 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #103 (line in Coconut source)
            except _coconut.NameError:  #103 (line in Coconut source)
                _coconut_tre_check_0 = False  #103 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #103 (line in Coconut source)
                (m, k,) = (asContT(inner), _Then(func, k),)  #103 (line in Coconut source)
                continue  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asContT(inner), _Then(func, k))  #103 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #104 (line in Coconut source)
                a = _coconut.unmatched  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #104 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_0:  #104 (line in Coconut source)
                a = _coconut_match_set_name_a  #104 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
                return _coconut_tail_call_of(k.apply)(a)  #105 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
            if not TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, _Lifted)  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #106 (line in Coconut source)
                    b = _coconut.unmatched  #106 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Lifted)):  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Lifted and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Lifted, '_Lifted', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #106 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #106 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_4[0]  #106 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_case_match_check_0:  #106 (line in Coconut source)
                    b = _coconut_match_set_name_b  #106 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
                return _coconut_tail_call_of(k.apply)(b)  #107 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut.unmatched  #108 (line in Coconut source)
                    action = _coconut.unmatched  #108 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Lifted)):  #108 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Lifted and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Lifted, '_Lifted', 1)  #108 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_5[0]  #108 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_case_match_check_0:  #108 (line in Coconut source)
                    action = _coconut_match_set_name_action  #108 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
                return _coconut_tail_call_of((bind))(action, k)  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
                _coconut_match_set_name_body = _coconut.unmatched  #110 (line in Coconut source)
                body = _coconut.unmatched  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _CallCC):  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _CallCC and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _CallCC, '_CallCC', 1)  #110 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #110 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_6[0]  #110 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_0:  #110 (line in Coconut source)
                body = _coconut_match_set_name_body  #110 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asContT(body(lambda x: ContT(_Escape(k, x)))), k)  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut.unmatched  #112 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #112 (line in Coconut source)
                cont = _coconut.unmatched  #112 (line in Coconut source)
                c = _coconut.unmatched  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Escape):  #112 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Escape and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Escape, '_Escape', 2)  #112 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #112 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_7[0]  #112 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_7[1]  #112 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0:  #112 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #112 (line in Coconut source)
                c = _coconut_match_set_name_c  #112 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
                return _coconut_tail_call_of(cont.apply)(c)  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                run = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Bind, 2)[0] or Bind, _coconut.unhandled_data_type(Pure, 1)[0] or Pure, _Lifted, _CallCC, _Escape))  #114 (line in Coconut source)
            run = _coconut_case_match_to_0  #114 (line in Coconut source)
            return _coconut_tail_call_of(run)(k)  #115 (line in Coconut source)
        return None  #100 (line in Coconut source)

_coconut_recursive_func_0 = _run  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #100 (line in Coconut source)


def _as_cont(k: T.Any) -> T.Any:  #118 (line in Coconut source)
    return k if (_coconut.isinstance)(k, (_Then, _Final)) else _Final(k)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_cont)  #118 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def runContT(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #122 (line in Coconut source)
    """
    runContT :: ContT r m a -> (a -> m r) -> m r
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asContT(m), _as_cont(k))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runContT)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def evalContT(m: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    evalContT :: Monad m => ContT r m r -> m r
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, pure)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalContT)  #129 (line in Coconut source)


def cont(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #136 (line in Coconut source)
    """
    cont :: ((a -> r) -> r) -> Cont r a
    """  #139 (line in Coconut source)
    return ContT(func)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cont)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def runCont(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #143 (line in Coconut source)
    """
    runCont :: Cont r a -> (a -> r) -> r
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, k)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCont)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def evalCont(m: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    evalCont :: Cont r r -> r
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, ident)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalCont)  #150 (line in Coconut source)


def mapContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #157 (line in Coconut source)
    """
    mapContT :: (m r -> m r) -> ContT r m a -> ContT r m a
    -- applies func to the final result
    """  #161 (line in Coconut source)
    return ContT(lambda k: func(runContT(m, k)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContT)  #157 (line in Coconut source)


def withContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #165 (line in Coconut source)
    """
    withContT :: ((b -> m r) -> (a -> m r)) -> ContT r m a -> ContT r m b
    -- transforms the continuation passed to m
    """  #169 (line in Coconut source)
    return ContT(lambda k: runContT(m, func(k)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withContT)  #165 (line in Coconut source)


mapCont = mapContT  #173 (line in Coconut source)
withCont = withContT  #174 (line in Coconut source)


def callCC(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], ContT]], T.Any]) -> ContT:  #177 (line in Coconut source)
    """
    callCC :: ((a -> ContT r m b) -> ContT r m a) -> ContT r m a
    -- call with current continuation: func gets an escape function, and
    --  calling escape(x) makes the whole callCC(...) return x at once
    """  #182 (line in Coconut source)
    return ContT(_CallCC(func))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCC)  #177 (line in Coconut source)


def resetT(m: T.Any) -> ContT:  #186 (line in Coconut source)
    """
    resetT :: Monad m => ContT r m r -> ContT r' m r
    -- delimits the continuations captured by shiftT inside m
    """  #190 (line in Coconut source)
    return ContT(lambda k: (bind)(evalContT(m), k))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetT)  #186 (line in Coconut source)


def shiftT(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #194 (line in Coconut source)
    """
    shiftT :: Monad m => ((a -> m r) -> ContT r m r) -> ContT r m a
    -- captures the continuation up to the nearest resetT as a function
    """  #198 (line in Coconut source)
    return ContT(lambda k: evalContT(func(k)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftT)  #194 (line in Coconut source)


def reset(m: T.Any) -> ContT:  #202 (line in Coconut source)
    """
    reset :: Cont r r -> Cont r' r
    -- delimits the continuations captured by shift inside m
    """  #206 (line in Coconut source)
    return ContT(lambda k: k(evalCont(m)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #202 (line in Coconut source)


def shift(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #210 (line in Coconut source)
    """
    shift :: ((a -> r) -> Cont r r) -> Cont r a
    -- captures the continuation up to the nearest reset as a function
    """  #214 (line in Coconut source)
    return ContT(lambda k: evalCont(func(k)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #210 (line in Coconut source)


def liftLocal(  #218 (line in Coconut source)
    asking: T.Any,  #219 (line in Coconut source)
    locally: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any],  #220 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #221 (line in Coconut source)
    m: T.Any  #222 (line in Coconut source)
    ) -> ContT:  #223 (line in Coconut source)
    """
    liftLocal :: Monad m => m r' -> ((r' -> r') -> m r -> m r) -> (r' -> r') -> ContT r m a -> ContT r m a
    -- runs m in the changed environment, but its continuation in the
    --  original one
    """  #228 (line in Coconut source)
    return ContT(  #229 (line in Coconut source)
        lambda k: (bind)(asking,  #230 (line in Coconut source)
            (lambda r: locally(func, runContT(m, lambda a: locally(const(r), k(a)))))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftLocal)  #218 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "ContT",  #237 (line in Coconut source)
    "Cont",  #238 (line in Coconut source)
    "asContT",  #239 (line in Coconut source)
    "runContT",  #240 (line in Coconut source)
    "evalContT",  #241 (line in Coconut source)
    "cont",  #242 (line in Coconut source)
    "runCont",  #243 (line in Coconut source)
    "evalCont",  #244 (line in Coconut source)
    "mapContT",  #245 (line in Coconut source)
    "withContT",  #246 (line in Coconut source)
    "mapCont",  #247 (line in Coconut source)
    "withCont",  #248 (line in Coconut source)
    "callCC",  #249 (line in Coconut source)
    "resetT",  #250 (line in Coconut source)
    "shiftT",  #251 (line in Coconut source)
    "reset",  #252 (line in Coconut source)
    "shift",  #253 (line in Coconut source)
    "liftLocal"]  #254 (line in Coconut source)
