#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x411b54d6

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.foldable import toList  #25 (line in Coconut source)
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
        return FreeBind(  #43 (line in Coconut source)
            self, lambda x: Pure(func(x)))  #44 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], func: T.Any) -> FreeMonad[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
        return FreeBind(self, func)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __toList__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)
        return _coconut_tail_call_of((either))(  #50 (line in Coconut source)
            lambda fx: [x for m in toList(fx) for x in toList(m)], lambda x: [x,],  #51 (line in Coconut source)
            resume(self))  #50 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __traverse__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of((either))(  #55 (line in Coconut source)
            lambda fx: fmap(Free, traverse(lambda m: traverse(func, m), fx)),  #56 (line in Coconut source)
            lambda x: fmap(Pure, func(x)),  #57 (line in Coconut source)
            resume(self))  #55 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return (_coconut.isinstance)(other, (Pure, Free, FreeBind)) and resume(self) == resume(other)  #61 (line in Coconut source)


    def __ne__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return not self == other  #63 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return hash(resume(self))  #65 (line in Coconut source)


    def __showsPrec__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        from prelude.base.show import showsPrec  #68 (line in Coconut source)
        _coconut_where_step_0 = resume(self)  #70 (line in Coconut source)
        _coconut_where_inner_0 = (  #71 (line in Coconut source)
            "Free " + showsPrec(11, _coconut_where_step_0.x)("") if (isinstance)(_coconut_where_step_0, Left)  #72 (line in Coconut source)
            else "Pure " + showsPrec(11, _coconut_where_step_0.x)(""))  #73 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #69 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FreeMonad = _coconut.class_named(_coconut_py_str('FreeMonad'))(_coconut_union_FreeMonad)  #29 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('x',)  #35 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Pure(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('x',)  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        x: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #35 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #35 (line in Coconut source)
        __iter_getitem__ = None  #35 (line in Coconut source)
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
    class _coconut_data_fields_Free(_coconut.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Free(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_Free[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('fx',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        fx: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)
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
    class _coconut_data_fields_FreeBind(_coconut.NamedTuple("FreeBind", [("m", 'T.Any'), ("cont", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class FreeBind(_coconut_union_FreeMonad[_coconut_typevar_A_0], _coconut_data_fields_FreeBind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('m', 'cont')  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        m: T.Any  #37 (line in Coconut source)
        cont: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, cont,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #37 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #37 (line in Coconut source)
        __iter_getitem__ = None  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'cont'))  #37 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    FreeMonad: _coconut.typing.TypeAlias = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Free[_coconut_typevar_A_0], FreeBind[_coconut_typevar_A_0]]  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_FreeMonad.__union_variants__ = (Pure, Free, FreeBind)  #29 (line in Coconut source)
    _coconut_union_FreeMonad.__union__ = _coconut_union_FreeMonad  #29 (line in Coconut source)
    FreeMonad = _coconut_union_FreeMonad  #29 (line in Coconut source)

_nullFree: FreeMonad[T.Any] = Pure(None)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def asFree(m: T.Any) -> FreeMonad[T.Any]:  #80 (line in Coconut source)
    """
    asFree :: Free f a -> Free f a
    -- resolves placeholders like pure(x) to Free
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullFree)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFree)  #80 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #88 (line in Coconut source)
    """
    A cons list of pending continuations, kept as a single continuation
    (so the conts list is a rope: _resume unpacks one element at a time,
    and nothing is ever copied or nested more than one level).
    """  #93 (line in Coconut source)

    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('conts',)  #88 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    def __call__(self, x: T.Any) -> FreeMonad[T.Any]:  #95 (line in Coconut source)
        return FreeBind(Pure(x), self)  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def _resume(m: FreeMonad[T.Any], conts: T.Any) -> Either[T.Any, T.Any]:  #98 (line in Coconut source)
    while True:  #98 (line in Coconut source)
        _coconut_case_match_to_0 = m  #99 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #100 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #100 (line in Coconut source)
            inner = _coconut.unmatched  #100 (line in Coconut source)
            cont = _coconut.unmatched  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FreeBind):  #100 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, FreeBind, 'FreeBind', 2)  #100 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #100 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #100 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0:  #100 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #100 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            try:  #101 (line in Coconut source)
                _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #101 (line in Coconut source)
            except _coconut.NameError:  #101 (line in Coconut source)
                _coconut_tre_check_0 = False  #101 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #101 (line in Coconut source)
                (m, conts,) = (asFree(inner), (cont, conts),)  #101 (line in Coconut source)
                continue  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                return _coconut_tail_call_of(_resume)(asFree(inner), (cont, conts))  #101 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
                assert not _coconut.isinstance(m, FreeBind)  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
                x = _coconut.unmatched  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #102 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  #102 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_case_match_check_0:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    assert _coconut.isinstance(m, Pure)  #102 (line in Coconut source)
                if not conts:  #103 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(x)  #104 (line in Coconut source)
                next_cont, rest = conts  #105 (line in Coconut source)
                _coconut_match_to_0 = next_cont  #106 (line in Coconut source)
                _coconut_match_check_0 = False  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_set_name_inner_conts = _coconut.unmatched  #106 (line in Coconut source)
                    inner_conts = _coconut.unmatched  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, _Conts):  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is _Conts and _coconut.len(_coconut_match_to_0) == 1 else _coconut_match_data_fields(_coconut_match_to_0, _Conts, '_Conts', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_inner_conts = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    inner_conts = _coconut_match_set_name_inner_conts  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    try:  #107 (line in Coconut source)
                        _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #107 (line in Coconut source)
                    except _coconut.NameError:  #107 (line in Coconut source)
                        _coconut_tre_check_0 = False  #107 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
                        (m, conts,) = (  #107 (line in Coconut source)
                            m, (  #108 (line in Coconut source)
                                inner_conts[0], (_Conts(inner_conts[1]), rest)  #110 (line in Coconut source)
                            ) if inner_conts else rest,)  #111 (line in Coconut source)
                        continue  #107 (line in Coconut source)
                    else:  #107 (line in Coconut source)
                        return _coconut_tail_call_of(_resume)(  #107 (line in Coconut source)
                            m, (  #108 (line in Coconut source)
                                inner_conts[0], (_Conts(inner_conts[1]), rest)  #110 (line in Coconut source)
                            ) if inner_conts else rest)  #111 (line in Coconut source)

                elif TYPE_CHECKING:  #107 (line in Coconut source)
                    assert not _coconut.isinstance(next_cont, _Conts)  #110 (line in Coconut source)
                try:  #113 (line in Coconut source)
                    _coconut_tre_check_0 = _resume is _coconut_recursive_func_0  #113 (line in Coconut source)
                except _coconut.NameError:  #113 (line in Coconut source)
                    _coconut_tre_check_0 = False  #113 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #113 (line in Coconut source)
                    (m, conts,) = (asFree(next_cont(x)), rest,)  #113 (line in Coconut source)
                    continue  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    return _coconut_tail_call_of(_resume)(asFree(next_cont(x)), rest)  #113 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut.unmatched  #114 (line in Coconut source)
                fx = _coconut.unmatched  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Free):  #114 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Free, 'Free', 1)  #114 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #114 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
                return _coconut_tail_call_of(Left)(fmap(lambda sub: FreeBind(sub, _Conts(conts)), fx) if conts else fx)  #115 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, FreeBind) or _coconut.isinstance(_coconut_case_match_to_0, Pure) or _coconut.isinstance(_coconut_case_match_to_0, Free):  #99 (line in Coconut source)
                    _coconut.match_already_handled()  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #99 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #99 (line in Coconut source)
                assert not _coconut.isinstance(m, (Pure, Free))  #99 (line in Coconut source)

        raise TypeError(f"not a free monad: {m!r}")  #116 (line in Coconut source)
        return None  #98 (line in Coconut source)


_coconut_recursive_func_0 = _resume  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #98 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def resume(m: T.Any) -> Either[T.Any, T.Any]:  #119 (line in Coconut source)
    """
    resume :: Functor f => Free f a -> Either (f (Free f a)) a
    -- the program's next step: Left(fx) for an instruction (whose fields
    --  hold the rest of the program), or Right(x) when it has finished
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_resume)(asFree(m), ())  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resume)  #119 (line in Coconut source)


def liftF(fx: T.Any) -> FreeMonad[T.Any]:  #128 (line in Coconut source)
    """
    liftF :: Functor f => f a -> Free f a
    -- the program that runs the single instruction fx
    """  #132 (line in Coconut source)
    return Free(fmap(Pure, fx))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #128 (line in Coconut source)


def wrap(fx: T.Any) -> FreeMonad[T.Any]:  #136 (line in Coconut source)
    """
    wrap :: f (Free f a) -> Free f a
    """  #139 (line in Coconut source)
    return Free(fx)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def foldFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #143 (line in Coconut source)
    """
    foldFree :: Monad m => (forall x. f x -> m x) -> Free f a -> m a
    -- interprets each instruction in the monad m with nat, a function
    --  from an instruction to an action of m (stack-safe for monads
    --  like IO and State)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: (bind)(nat(fx), _coconut_partial(foldFree, nat)), pure, resume(m))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFree)  #143 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    iterM :: (Traversable f, Monad m) => (f (m a) -> m a) -> Free f a -> m a
    -- interprets the program with an algebra whose instruction fields
    --  hold the actions for the rest of the program
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: alg(fmap(_coconut_partial(iterM, alg), fx)), pure, resume(m))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #153 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    -- folds the program with an algebra whose instruction fields hold the
    --  results of the rest of the program
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: alg(fmap(_coconut_partial(iter, alg), fx)), ident, resume(m))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #162 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    retract :: Monad f => Free f a -> f a
    -- runs a program whose instructions are themselves actions of a monad
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(foldFree)(ident, m)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def hoistFree(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeMonad[T.Any]:  #179 (line in Coconut source)
    """
    hoistFree :: Functor g => (forall a. f a -> g a) -> Free f b -> Free g b
    -- translates every instruction with nat
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: Free(fmap(_coconut_partial(hoistFree, nat), nat(fx))), Pure, resume(m))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFree)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def iterA(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    iterA :: (Applicative p, Functor f) => (f (p a) -> p a) -> Free f a -> p a
    -- iterM, which only needs an Applicative
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(iterM)(alg, m)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterA)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def cutoff(n: int, m: T.Any) -> FreeMonad[T.Any]:  #195 (line in Coconut source)
    """
    cutoff :: Functor f => Integer -> Free f a -> Free f (Maybe a)
    -- m's result, or Nothing if it needs more than n instructions
    """  #199 (line in Coconut source)
    if n <= 0:  #202 (line in Coconut source)
        return Pure(nothing)  #201 (line in Coconut source)
    return _coconut_tail_call_of((either))(lambda fx: Free(fmap(_coconut_partial(cutoff, n - 1), fx)), _coconut_forward_compose(Just, Pure), resume(m))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #195 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    unfoldM :: (Traversable f, Monad m) => (b -> m (Either a (f b))) -> b -> m (Free f a)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(seed), _coconut_lambda_partial(either,  #211 (line in Coconut source)
        _coconut_base_compose(Pure, (pure, 0, False)), lambda fb: fmap(Free, traverse(_coconut_partial(unfoldM, func), fb))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #207 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def toFreeT(m: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #219 (line in Coconut source)
    while True:  #216 (line in Coconut source)
        from prelude.Control.Monad.Trans.Free import toFreeT  #220 (line in Coconut source)
        try:  #221 (line in Coconut source)
            _coconut_tre_check_0 = toFreeT is _coconut_recursive_func_1  #221 (line in Coconut source)
        except _coconut.NameError:  #221 (line in Coconut source)
            _coconut_tre_check_0 = False  #221 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #221 (line in Coconut source)
            continue  #221 (line in Coconut source)
        else:  #221 (line in Coconut source)
            return _coconut_tail_call_of(toFreeT)(m)  #221 (line in Coconut source)
        return None  #216 (line in Coconut source)


_coconut_recursive_func_1 = toFreeT  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #216 (line in Coconut source)


__all__ = [  #224 (line in Coconut source)
    "FreeMonad",  #225 (line in Coconut source)
    "Free",  #226 (line in Coconut source)
    "Pure",  #227 (line in Coconut source)
    "FreeBind",  #228 (line in Coconut source)
    "asFree",  #229 (line in Coconut source)
    "resume",  #230 (line in Coconut source)
    "liftF",  #231 (line in Coconut source)
    "wrap",  #232 (line in Coconut source)
    "foldFree",  #233 (line in Coconut source)
    "iterM",  #234 (line in Coconut source)
    "iter",  #235 (line in Coconut source)
    "retract",  #236 (line in Coconut source)
    "hoistFree",  #237 (line in Coconut source)
    "iterA",  #238 (line in Coconut source)
    "cutoff",  #239 (line in Coconut source)
    "unfoldM",  #240 (line in Coconut source)
    "toFreeT"]  #241 (line in Coconut source)
