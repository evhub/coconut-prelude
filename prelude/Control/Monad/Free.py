#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafcf53cd

# Compiled with Coconut version 3.3.1-post_dev8
# This file was compiled from ../../../prelude-source/Control/Monad/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Free: free monads (as in Haskell's free package), for
writing a program against a functor of instructions and interpreting it
in different ways (foldFree, iterM, iter).

A free monad is Pure(x) (a finished program) or Free(fx) (an instruction
fx whose fields hold the rest of the program). A third case, FreeBind,
holds binds unevaluated until resume reassociates them, so long programs
don't overflow the stack. Inspect programs with resume, which only ever
returns Pure or Free steps, rather than by matching on them directly.

The instruction type needs an __fmap__ that maps over the rest of the
program only, e.g.

    data Say(msg, next):
        def __fmap__(self, func) = Say(self.msg, func(self.next))

    data Ask(cont):
        def __fmap__(self, func) = Ask(self.cont ..> func)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import asTypeOf  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
class _coconut_case_data_FreeMonad(_coconut.case_data, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Free f a = Pure a | Free (f (Free f a))
    -- the type is FreeMonad (in Coconut, a case data type's name can't
    --  also be one of its constructors' names)
    """  #33 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __pure__(x: T.Any) -> FreeMonad[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call(Pure, x)  #39 (line in Coconut source)



    @_coconut_tco  #41 (line in Coconut source)
    def __fmap__(self: FreeMonad[_coconut_typevar_A_0], func: T.Any) -> FreeMonad[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return _coconut_tail_call(FreeBind, self, lambda x: Pure(func(x)))  #41 (line in Coconut source)



    @_coconut_tco  #43 (line in Coconut source)
    def __bind__(self: FreeMonad[_coconut_typevar_A_0], func: T.Any) -> FreeMonad[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return _coconut_tail_call(FreeBind, self, func)  #43 (line in Coconut source)



    def __showsPrec__(self: FreeMonad[_coconut_typevar_A_0], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        from prelude.base.show import showsPrec  #46 (line in Coconut source)
        _coconut_where_step_0 = resume(self)  #48 (line in Coconut source)
        _coconut_where_inner_0 = ("Free " + showsPrec(11, _coconut_where_step_0.x)("") if (isinstance)(_coconut_where_step_0, Left) else "Pure " + showsPrec(11, _coconut_where_step_0.x)(""))  #49 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #47 (line in Coconut source)


_coconut_case_data_FreeMonad.__name__ = _coconut_case_data_FreeMonad.__qualname__ = _coconut_py_str('FreeMonad')  #28 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('x',)  #34 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Pure(_coconut_case_data_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.case_data_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('x',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('fx',)  #35 (line in Coconut source)
        def __new__(cls, fx: 'T.Any') -> 'Free[_coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def fx(self) -> 'T.Any':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Free(_coconut_case_data_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Free[_coconut_typevar_A_0], _coconut.case_data_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('fx',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_FreeBind(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('m', 'cont')  #36 (line in Coconut source)
        def __new__(cls, m: 'T.Any', cont: 'T.Any') -> 'FreeBind[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def m(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def cont(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_FreeBind(_coconut.typing.NamedTuple("FreeBind", [("m", 'T.Any'), ("cont", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class FreeBind(_coconut_case_data_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_FreeBind[_coconut_typevar_A_0], _coconut.case_data_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('m', 'cont')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, cont,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    FreeMonad = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]]  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    FreeMonad = _coconut_case_data_FreeMonad  #28 (line in Coconut source)

_nullFree: FreeMonad[T.Any] = Pure(None)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def asFree(m: T.Any) -> FreeMonad[T.Any]:  #58 (line in Coconut source)
    """
    asFree :: Free f a -> Free f a
    -- resolves placeholders like pure(x) to Free
    """  #62 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullFree)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFree)  #58 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #66 (line in Coconut source)
    """
    A cons list of pending continuations, kept as a single continuation
    (so the conts list is a rope: _resume unpacks one element at a time,
    and nothing is ever copied or nested more than one level).
    """  #71 (line in Coconut source)

    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('conts',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __call__(self, x: T.Any) -> FreeMonad[T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call(FreeBind, Pure(x), self)  #73 (line in Coconut source)



@_coconut_tco  #76 (line in Coconut source)
def _resume(m: FreeMonad[T.Any], conts: T.Any) -> Either[T.Any, T.Any]:  #76 (line in Coconut source)
    while True:  #76 (line in Coconut source)
        _coconut_case_match_to_0 = m  #77 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            inner = _coconut_sentinel  #78 (line in Coconut source)
            cont = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_match_temp_0 = FreeBind  #78 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #78 (line in Coconut source)
        _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            _coconut_case_match_check_0 = False  #78 (line in Coconut source)
            if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, FreeBind)):  #78 (line in Coconut source)
                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #78 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 2:  #78 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_2[1]  #78 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 2  #78 (line in Coconut source)
                        if _coconut_match_temp_3:  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #78 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, FreeBind)):  #78 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(FreeBind, _coconut_case_match_to_0)  # type: _coconut.bool  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_case_match_check_0:  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #78 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                        if _coconut_match_temp_4:  #78 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'FreeBind' only supports 1)")  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #78 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #78 (line in Coconut source)
                        if not _coconut_match_temp_4:  #78 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(FreeBind, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #78 (line in Coconut source)
                                raise _coconut.TypeError("FreeBind.__match_args__ must be a tuple")  #78 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 2:  #78 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'FreeBind' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #78 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #78 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[1], _coconut_sentinel)  #78 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #78 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_6  #78 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_7  #78 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
                        if _coconut_case_match_check_0:  #78 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #78 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #78 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #78 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #78 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            try:  #79 (line in Coconut source)
                _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #79 (line in Coconut source)
            except _coconut.NameError:  #79 (line in Coconut source)
                _coconut_tre_check_0 = False  #79 (line in Coconut source)
            if _coconut_tre_check_0:  #79 (line in Coconut source)
                (m, conts,) = (asFree(inner), (cont, conts),)  #79 (line in Coconut source)
                continue  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                return _coconut_tail_call(_resume, asFree(inner), (cont, conts))  #79 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_match_temp_8 = Pure  #80 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #80 (line in Coconut source)
            _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0:  #80 (line in Coconut source)
                _coconut_case_match_check_0 = False  #80 (line in Coconut source)
                if not _coconut_case_match_check_0:  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                    if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Pure)):  #80 (line in Coconut source)
                        if TYPE_CHECKING:  #80 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0  #80 (line in Coconut source)
                        else:  #80 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #80 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #80 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #80 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #80 (line in Coconut source)
                            if _coconut_match_temp_11:  #80 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
                    if _coconut_case_match_check_0:  #80 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #80 (line in Coconut source)
                            x = _coconut_match_set_name_x  #80 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                    if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Pure)):  #80 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_self_match(Pure, _coconut_case_match_to_0)  # type: _coconut.bool  #80 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #80 (line in Coconut source)
                    if _coconut_case_match_check_0:  #80 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #80 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                            if _coconut_match_temp_12:  #80 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_case_match_to_0  #80 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
                            if _coconut_case_match_check_0:  #80 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #80 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #80 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #80 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                            if not _coconut_match_temp_12:  #80 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #80 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #80 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #80 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #80 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #80 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #80 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #80 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_14  #80 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #80 (line in Coconut source)
                            if _coconut_case_match_check_0:  #80 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #80 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #80 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
                if not conts:  #81 (line in Coconut source)
                    return _coconut_tail_call(Right, x)  #82 (line in Coconut source)
                next_cont, rest = conts  #83 (line in Coconut source)
                _coconut_match_to_0 = next_cont  #84 (line in Coconut source)
                _coconut_match_check_0 = False  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    inner_conts = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_temp_15 = _Conts  #84 (line in Coconut source)
                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #84 (line in Coconut source)
                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)
                    if not _coconut_match_check_0:  #84 (line in Coconut source)
                        _coconut_match_set_name_inner_conts = _coconut_sentinel  #84 (line in Coconut source)
                        if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_to_0, _Conts)):  #84 (line in Coconut source)
                            if TYPE_CHECKING:  #84 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_to_0  #84 (line in Coconut source)
                            else:  #84 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #84 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) >= 1:  #84 (line in Coconut source)
                                _coconut_match_set_name_inner_conts = _coconut_match_temp_17[0]  #84 (line in Coconut source)
                                _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #84 (line in Coconut source)
                                if _coconut_match_temp_18:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_match_check_0:  #84 (line in Coconut source)
                            if _coconut_match_set_name_inner_conts is not _coconut_sentinel:  #84 (line in Coconut source)
                                inner_conts = _coconut_match_set_name_inner_conts  #84 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                        if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_to_0, _Conts)):  #84 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_self_match(_Conts, _coconut_match_to_0)  # type: _coconut.bool  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_match_check_0:  #84 (line in Coconut source)
                            _coconut_match_check_0 = False  #84 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                                _coconut_match_set_name_inner_conts = _coconut_sentinel  #84 (line in Coconut source)
                                if _coconut_match_temp_19:  #84 (line in Coconut source)
                                    _coconut_match_set_name_inner_conts = _coconut_match_to_0  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)
                                if _coconut_match_check_0:  #84 (line in Coconut source)
                                    if _coconut_match_set_name_inner_conts is not _coconut_sentinel:  #84 (line in Coconut source)
                                        inner_conts = _coconut_match_set_name_inner_conts  #84 (line in Coconut source)

                            if not _coconut_match_check_0:  #84 (line in Coconut source)
                                _coconut_match_set_name_inner_conts = _coconut_sentinel  #84 (line in Coconut source)
                                if not _coconut_match_temp_19:  #84 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut.getattr(_Conts, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple):  #84 (line in Coconut source)
                                        raise _coconut.TypeError("_Conts.__match_args__ must be a tuple")  #84 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_20) < 1:  #84 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Conts' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #84 (line in Coconut source)
                                    _coconut_match_temp_21 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_20[0], _coconut_sentinel)  #84 (line in Coconut source)
                                    if _coconut_match_temp_21 is not _coconut_sentinel:  #84 (line in Coconut source)
                                        _coconut_match_set_name_inner_conts = _coconut_match_temp_21  #84 (line in Coconut source)
                                        _coconut_match_check_0 = True  #84 (line in Coconut source)
                                if _coconut_match_check_0:  #84 (line in Coconut source)
                                    if _coconut_match_set_name_inner_conts is not _coconut_sentinel:  #84 (line in Coconut source)
                                        inner_conts = _coconut_match_set_name_inner_conts  #84 (line in Coconut source)




                if _coconut_match_check_0:  #84 (line in Coconut source)
                    try:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #85 (line in Coconut source)
                    except _coconut.NameError:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = False  #85 (line in Coconut source)
                    if _coconut_tre_check_0:  #85 (line in Coconut source)
                        (m, conts,) = (m, (inner_conts[0], (_Conts(inner_conts[1]), rest)) if inner_conts else rest,)  #85 (line in Coconut source)
                        continue  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        return _coconut_tail_call(_resume, m, (inner_conts[0], (_Conts(inner_conts[1]), rest)) if inner_conts else rest)  #85 (line in Coconut source)

                try:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #86 (line in Coconut source)
                except _coconut.NameError:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = False  #86 (line in Coconut source)
                if _coconut_tre_check_0:  #86 (line in Coconut source)
                    (m, conts,) = (asFree(next_cont(x)), rest,)  #86 (line in Coconut source)
                    continue  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    return _coconut_tail_call(_resume, asFree(next_cont(x)), rest)  #86 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                fx = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_match_temp_22 = Free  #87 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #87 (line in Coconut source)
            _coconut_case_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_case_match_check_0:  #87 (line in Coconut source)
                _coconut_case_match_check_0 = False  #87 (line in Coconut source)
                if not _coconut_case_match_check_0:  #87 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_sentinel  #87 (line in Coconut source)
                    if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Free)):  #87 (line in Coconut source)
                        if TYPE_CHECKING:  #87 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_case_match_to_0  #87 (line in Coconut source)
                        else:  #87 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #87 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_24) >= 1:  #87 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_24[0]  #87 (line in Coconut source)
                            _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #87 (line in Coconut source)
                            if _coconut_match_temp_25:  #87 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
                    if _coconut_case_match_check_0:  #87 (line in Coconut source)
                        if _coconut_match_set_name_fx is not _coconut_sentinel:  #87 (line in Coconut source)
                            fx = _coconut_match_set_name_fx  #87 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                    if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Free)):  #87 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_self_match(Free, _coconut_case_match_to_0)  # type: _coconut.bool  #87 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #87 (line in Coconut source)
                    if _coconut_case_match_check_0:  #87 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #87 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_sentinel  #87 (line in Coconut source)
                            if _coconut_match_temp_26:  #87 (line in Coconut source)
                                _coconut_match_set_name_fx = _coconut_case_match_to_0  #87 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
                            if _coconut_case_match_check_0:  #87 (line in Coconut source)
                                if _coconut_match_set_name_fx is not _coconut_sentinel:  #87 (line in Coconut source)
                                    fx = _coconut_match_set_name_fx  #87 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #87 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_sentinel  #87 (line in Coconut source)
                            if not _coconut_match_temp_26:  #87 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(Free, '__match_args__', ())  # type: _coconut.typing.Any  #87 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #87 (line in Coconut source)
                                    raise _coconut.TypeError("Free.__match_args__ must be a tuple")  #87 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) < 1:  #87 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Free' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #87 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[0], _coconut_sentinel)  #87 (line in Coconut source)
                                if _coconut_match_temp_28 is not _coconut_sentinel:  #87 (line in Coconut source)
                                    _coconut_match_set_name_fx = _coconut_match_temp_28  #87 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #87 (line in Coconut source)
                            if _coconut_case_match_check_0:  #87 (line in Coconut source)
                                if _coconut_match_set_name_fx is not _coconut_sentinel:  #87 (line in Coconut source)
                                    fx = _coconut_match_set_name_fx  #87 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
                return _coconut_tail_call(Left, fmap(lambda sub: FreeBind(sub, _Conts(conts)), fx) if conts else fx)  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, FreeBind):  #77 (line in Coconut source)
                    _coconut.match_already_handled()  #77 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, Pure):  #77 (line in Coconut source)
                    _coconut.match_already_handled()  #77 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, Free):  #77 (line in Coconut source)
                    _coconut.match_already_handled()  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #77 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #77 (line in Coconut source)

        raise TypeError("not a free monad: {_coconut_format_0!r}".format(_coconut_format_0=(m)))  #89 (line in Coconut source)
        return None  #76 (line in Coconut source)


_coconut_recursive_func_0 = _resume  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #76 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def resume(m: T.Any) -> Either[T.Any, T.Any]:  #92 (line in Coconut source)
    """
    resume :: Functor f => Free f a -> Either (f (Free f a)) a
    -- the program's next step: Left(fx) for an instruction (whose fields
    --  hold the rest of the program), or Right(x) when it has finished
    """  #97 (line in Coconut source)
    return _coconut_tail_call(_resume, asFree(m), ())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resume)  #92 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def liftF(fx: T.Any) -> FreeMonad[T.Any]:  #101 (line in Coconut source)
    """
    liftF :: Functor f => f a -> Free f a
    -- the program that runs the single instruction fx
    """  #105 (line in Coconut source)
    return _coconut_tail_call(Free, fmap(Pure, fx))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def wrap(fx: T.Any) -> FreeMonad[T.Any]:  #109 (line in Coconut source)
    """
    wrap :: f (Free f a) -> Free f a
    """  #112 (line in Coconut source)
    return _coconut_tail_call(Free, fx)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def foldFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    foldFree :: Monad m => (forall x. f x -> m x) -> Free f a -> m a
    -- interprets each instruction in the monad m with nat, a function
    --  from an instruction to an action of m (stack-safe for monads
    --  like IO and State)
    """  #122 (line in Coconut source)
    return _coconut_tail_call((either), lambda fx: (bind)(nat(fx), _coconut_partial(foldFree, nat)), pure, resume(m))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFree)  #116 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    iterM :: (Traversable f, Monad m) => (f (m a) -> m a) -> Free f a -> m a
    -- interprets the program with an algebra whose instruction fields
    --  hold the actions for the rest of the program
    """  #131 (line in Coconut source)
    return _coconut_tail_call((either), lambda fx: alg(fmap(_coconut_partial(iterM, alg), fx)), pure, resume(m))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #126 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #135 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    -- folds the program with an algebra whose instruction fields hold the
    --  results of the rest of the program
    """  #140 (line in Coconut source)
    return _coconut_tail_call((either), lambda fx: alg(fmap(_coconut_partial(iter, alg), fx)), ident, resume(m))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #135 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    retract :: Monad f => Free f a -> f a
    -- runs a program whose instructions are themselves actions of a monad
    """  #148 (line in Coconut source)
    return _coconut_tail_call(foldFree, ident, m)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def hoistFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeMonad[T.Any]:  #152 (line in Coconut source)
    """
    hoistFree :: Functor g => (forall a. f a -> g a) -> Free f b -> Free g b
    -- translates every instruction with nat
    """  #156 (line in Coconut source)
    return _coconut_tail_call((either), lambda fx: Free(fmap(_coconut_partial(hoistFree, nat), nat(fx))), Pure, resume(m))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFree)  #152 (line in Coconut source)


__all__ = ["FreeMonad", "Free", "Pure", "FreeBind", "asFree", "resume", "liftF", "wrap", "foldFree", "iterM", "iter", "retract", "hoistFree"]  #160 (line in Coconut source)
