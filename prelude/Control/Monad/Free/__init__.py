#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd04b6327

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Monad/Free/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.base.classes import fmap  #26 (line in Coconut source)
from prelude.base.classes import Monadic  #26 (line in Coconut source)
from prelude.base.classes import pure  #26 (line in Coconut source)
from prelude.base.classes import bind  #26 (line in Coconut source)
from prelude.base.classes import asTypeOf  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_FreeMonad: 'FreeMonad[_coconut.typing.Any]'  #29 (line in Coconut source)
class _coconut_union_FreeMonad(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    data Free f a = Pure a | Free (f (Free f a))
    -- the type is FreeMonad (in Coconut, a union's variants are bound beside
    --  it, so none of them can share its name)
    """  #34 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FreeMonad[_coconut.typing.Any]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FreeMonad[_coconut.typing.Any]]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Free', 'FreeBind')  #29 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> FreeMonad[T.Any]:  #41 (line in Coconut source)
        return Pure(x)  #41 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], func: T.Any) -> FreeMonad[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return FreeBind(self, lambda x: Pure(func(x)))  #43 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], func: T.Any) -> FreeMonad[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return FreeBind(self, func)  #45 (line in Coconut source)


    def __showsPrec__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
        from prelude.base.show import showsPrec  #48 (line in Coconut source)
        _coconut_where_step_0 = resume(self)  #50 (line in Coconut source)
        _coconut_where_inner_0 = (  #51 (line in Coconut source)
            "Free " + showsPrec(11, _coconut_where_step_0.x)("") if (isinstance)(_coconut_where_step_0, Left)  #52 (line in Coconut source)
            else "Pure " + showsPrec(11, _coconut_where_step_0.x)(""))  #53 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #49 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FreeMonad'))(_coconut_union_FreeMonad)  #29 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('x',)  #35 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Pure(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('x',)  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        x: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('fx',)  #36 (line in Coconut source)
        def __new__(cls, fx: 'T.Any') -> 'Free[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def fx(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Free(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Free[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('fx',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        fx: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_FreeBind(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('m', 'cont')  #37 (line in Coconut source)
        def __new__(cls, m: 'T.Any', cont: 'T.Any') -> 'FreeBind[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def m(self) -> 'T.Any':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def cont(self) -> 'T.Any':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_FreeBind(_coconut.typing.NamedTuple("FreeBind", [("m", 'T.Any'), ("cont", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class FreeBind(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_FreeBind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('m', 'cont')  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        m: T.Any  #37 (line in Coconut source)
        cont: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, cont,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'cont'))  #37 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    FreeMonad = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]]  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_FreeMonad.__union_variants__ = (Pure, Free, FreeBind)  #29 (line in Coconut source)
    _coconut_union_FreeMonad.__union__ = _coconut_union_FreeMonad  #29 (line in Coconut source)
    FreeMonad = _coconut_union_FreeMonad  #29 (line in Coconut source)

_nullFree: FreeMonad[T.Any] = Pure(None)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def asFree(m: T.Any) -> FreeMonad[T.Any]:  #60 (line in Coconut source)
    """
    asFree :: Free f a -> Free f a
    -- resolves placeholders like pure(x) to Free
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullFree)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFree)  #60 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #68 (line in Coconut source)
    """
    A cons list of pending continuations, kept as a single continuation
    (so the conts list is a rope: _resume unpacks one element at a time,
    and nothing is ever copied or nested more than one level).
    """  #73 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('conts',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __call__(self, x: T.Any) -> FreeMonad[T.Any]:  #75 (line in Coconut source)
        return FreeBind(Pure(x), self)  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _resume(m: FreeMonad[T.Any], conts: T.Any) -> Either[T.Any, T.Any]:  #78 (line in Coconut source)
    while True:  #78 (line in Coconut source)
        _coconut_case_match_to_0 = m  #79 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #80 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #80 (line in Coconut source)
            inner = _coconut_sentinel  #80 (line in Coconut source)
            cont = _coconut_sentinel  #80 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FreeBind):  #80 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, FreeBind, 'FreeBind', 2)  #80 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #80 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
        if _coconut_case_match_check_0:  #80 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #80 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            try:  #81 (line in Coconut source)
                _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #81 (line in Coconut source)
            except _coconut.NameError:  #81 (line in Coconut source)
                _coconut_tre_check_0 = False  #81 (line in Coconut source)
            if _coconut_tre_check_0:  #81 (line in Coconut source)
                (m, conts,) = (asFree(inner), (cont, conts),)  #81 (line in Coconut source)
                continue  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                return _coconut_tail_call_of(_resume)(asFree(inner), (cont, conts))  #81 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                try: assert not _coconut.isinstance(m, FreeBind)  #82 (line in Coconut source)
                finally: pass  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #82 (line in Coconut source)
                x = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #82 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  #82 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #82 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    try: assert _coconut.isinstance(m, Pure)  #82 (line in Coconut source)
                    finally: pass  #82 (line in Coconut source)
                if not conts:  #83 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(x)  #84 (line in Coconut source)
                next_cont, rest = conts  #85 (line in Coconut source)
                _coconut_match_to_0 = next_cont  #86 (line in Coconut source)
                _coconut_match_check_0 = False  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_match_set_name_inner_conts = _coconut_sentinel  #86 (line in Coconut source)
                    inner_conts = _coconut_sentinel  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, _Conts):  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is _Conts and _coconut.len(_coconut_match_to_0) == 1 else _coconut_match_data_fields(_coconut_match_to_0, _Conts, '_Conts', 1)  #86 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_inner_conts = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    inner_conts = _coconut_match_set_name_inner_conts  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    try:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #87 (line in Coconut source)
                    except _coconut.NameError:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = False  #87 (line in Coconut source)
                    if _coconut_tre_check_0:  #87 (line in Coconut source)
                        (m, conts,) = (m, (inner_conts[0], (_Conts(inner_conts[1]), rest)) if inner_conts else rest,)  #87 (line in Coconut source)
                        continue  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        return _coconut_tail_call_of(_resume)(m, (inner_conts[0], (_Conts(inner_conts[1]), rest)) if inner_conts else rest)  #87 (line in Coconut source)

                elif TYPE_CHECKING:  #87 (line in Coconut source)
                    try: assert not _coconut.isinstance(next_cont, _Conts)  #87 (line in Coconut source)
                    finally: pass  #87 (line in Coconut source)
                try:  #88 (line in Coconut source)
                    _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #88 (line in Coconut source)
                except _coconut.NameError:  #88 (line in Coconut source)
                    _coconut_tre_check_0 = False  #88 (line in Coconut source)
                if _coconut_tre_check_0:  #88 (line in Coconut source)
                    (m, conts,) = (asFree(next_cont(x)), rest,)  #88 (line in Coconut source)
                    continue  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    return _coconut_tail_call_of(_resume)(asFree(next_cont(x)), rest)  #88 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #89 (line in Coconut source)
                fx = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Free):  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Free, 'Free', 1)  #89 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_match_temp_3[0]  #89 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_0:  #89 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #89 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
                return _coconut_tail_call_of(Left)(fmap(lambda sub: FreeBind(sub, _Conts(conts)), fx) if conts else fx)  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, FreeBind) or _coconut.isinstance(_coconut_case_match_to_0, Pure) or _coconut.isinstance(_coconut_case_match_to_0, Free):  #79 (line in Coconut source)
                    _coconut.match_already_handled()  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #79 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)
                try: assert not _coconut.isinstance(m, (Pure, Free))  #79 (line in Coconut source)
                finally: pass  #79 (line in Coconut source)

        raise TypeError(f"not a free monad: {m!r}")  #91 (line in Coconut source)
        return None  #78 (line in Coconut source)


_coconut_recursive_func_0 = _resume  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #78 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def resume(m: T.Any) -> Either[T.Any, T.Any]:  #94 (line in Coconut source)
    """
    resume :: Functor f => Free f a -> Either (f (Free f a)) a
    -- the program's next step: Left(fx) for an instruction (whose fields
    --  hold the rest of the program), or Right(x) when it has finished
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_resume)(asFree(m), ())  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resume)  #94 (line in Coconut source)


def liftF(fx: T.Any) -> FreeMonad[T.Any]:  #103 (line in Coconut source)
    """
    liftF :: Functor f => f a -> Free f a
    -- the program that runs the single instruction fx
    """  #107 (line in Coconut source)
    return Free(fmap(Pure, fx))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #103 (line in Coconut source)


def wrap(fx: T.Any) -> FreeMonad[T.Any]:  #111 (line in Coconut source)
    """
    wrap :: f (Free f a) -> Free f a
    """  #114 (line in Coconut source)
    return Free(fx)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def foldFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    foldFree :: Monad m => (forall x. f x -> m x) -> Free f a -> m a
    -- interprets each instruction in the monad m with nat, a function
    --  from an instruction to an action of m (stack-safe for monads
    --  like IO and State)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: (bind)(nat(fx), _coconut_partial(foldFree, nat)), pure, resume(m))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFree)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    iterM :: (Traversable f, Monad m) => (f (m a) -> m a) -> Free f a -> m a
    -- interprets the program with an algebra whose instruction fields
    --  hold the actions for the rest of the program
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: alg(fmap(_coconut_partial(iterM, alg), fx)), pure, resume(m))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #128 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    -- folds the program with an algebra whose instruction fields hold the
    --  results of the rest of the program
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: alg(fmap(_coconut_partial(iter, alg), fx)), ident, resume(m))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    retract :: Monad f => Free f a -> f a
    -- runs a program whose instructions are themselves actions of a monad
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(foldFree)(ident, m)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def hoistFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeMonad[T.Any]:  #154 (line in Coconut source)
    """
    hoistFree :: Functor g => (forall a. f a -> g a) -> Free f b -> Free g b
    -- translates every instruction with nat
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: Free(fmap(_coconut_partial(hoistFree, nat), nat(fx))), Pure, resume(m))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFree)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def iterA(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    iterA :: (Applicative p, Functor f) => (f (p a) -> p a) -> Free f a -> p a
    -- iterM, which only needs an Applicative
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(iterM)(alg, m)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterA)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def cutoff(n: int, m: T.Any) -> FreeMonad[T.Any]:  #170 (line in Coconut source)
    """
    cutoff :: Functor f => Integer -> Free f a -> Free f (Maybe a)
    -- m's result, or Nothing if it needs more than n instructions
    """  #174 (line in Coconut source)
    if n <= 0:  #175 (line in Coconut source)
        return Pure(nothing)  #175 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: Free(fmap(_coconut_partial(cutoff, n - 1), fx)), _coconut_forward_compose(Just, Pure), resume(m))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    unfoldM :: (Traversable f, Monad m) => (b -> m (Either a (f b))) -> b -> m (Free f a)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(seed), _coconut_lambda_partial(either, _coconut_base_compose(Pure, (pure, 0, False)), lambda fb: fmap(Free, traverse(_coconut_partial(unfoldM, func), fb))))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def toFreeT(m: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #188 (line in Coconut source)
    while True:  #185 (line in Coconut source)
        from prelude.Control.Monad.Trans.Free import toFreeT  #189 (line in Coconut source)
        try:  #190 (line in Coconut source)
            _coconut_tre_check_0 = toFreeT is _coconut_recursive_func_1  #190 (line in Coconut source)
        except _coconut.NameError:  #190 (line in Coconut source)
            _coconut_tre_check_0 = False  #190 (line in Coconut source)
        if _coconut_tre_check_0:  #190 (line in Coconut source)
            continue  #190 (line in Coconut source)
        else:  #190 (line in Coconut source)
            return _coconut_tail_call_of(toFreeT)(m)  #190 (line in Coconut source)
        return None  #185 (line in Coconut source)


_coconut_recursive_func_1 = toFreeT  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #185 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    "FreeMonad",  #194 (line in Coconut source)
    "Free",  #195 (line in Coconut source)
    "Pure",  #196 (line in Coconut source)
    "FreeBind",  #197 (line in Coconut source)
    "asFree",  #198 (line in Coconut source)
    "resume",  #199 (line in Coconut source)
    "liftF",  #200 (line in Coconut source)
    "wrap",  #201 (line in Coconut source)
    "foldFree",  #202 (line in Coconut source)
    "iterM",  #203 (line in Coconut source)
    "iter",  #204 (line in Coconut source)
    "retract",  #205 (line in Coconut source)
    "hoistFree",  #206 (line in Coconut source)
    "iterA",  #207 (line in Coconut source)
    "cutoff",  #208 (line in Coconut source)
    "unfoldM",  #209 (line in Coconut source)
    "toFreeT"]  #210 (line in Coconut source)
