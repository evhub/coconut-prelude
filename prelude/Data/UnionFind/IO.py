#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa33477d0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/UnionFind/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.UnionFind.IO (the union-find package): Tarjan's sets of points, which
can be joined, and asked if they've been joined. Each set has a descriptor.

    @do
    async def example() -> IO[bool]:
        a = await fresh("a")
        b = await fresh("b")
        await union(a, b)
        return await equivalent(a, b)       # True
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import liftA2  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #19 (line in Coconut source)


class _coconut_union__Link(_coconut.union_base):  #22 (line in Coconut source)
    """What a point is: one with a descriptor, for its whole set, or another way to refer to one."""  #23 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Info], _coconut.typing.Type[_Joined]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Link]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('_Info', '_Joined')  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Link = _coconut.class_named(_coconut_py_str('_Link'))(_coconut_union__Link)  #22 (line in Coconut source)
class _Info(_coconut_union__Link, _coconut.NamedTuple("_Info", [("weight", 'int'), ("descriptor", 'T.Any')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('weight', 'descriptor')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        weight: int  #24 (line in Coconut source)
        descriptor: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weight, descriptor,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weight', 'descriptor'))  #24 (line in Coconut source)
class _Joined(_coconut_union__Link, _coconut.NamedTuple("_Joined", [("to", 'T.Any')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('to',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        to: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to',))  #25 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    _Link = _Info | _Joined  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union__Link.__union_variants__ = (_Info, _Joined)  #22 (line in Coconut source)
    _coconut_union__Link.__union__ = _coconut_union__Link  #22 (line in Coconut source)
    _Link = _coconut_union__Link  #22 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Point(_coconut.typing.Tuple['IORef[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('link',)  #28 (line in Coconut source)
        def __new__(cls, link: 'IORef[T.Any]') -> 'Point[_coconut.typing.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def link(self) -> 'IORef[T.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Point(_coconut.NamedTuple("Point", [("link", 'IORef[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Point(_coconut_data_fields_Point[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Point a
    -- an element of a set whose descriptor is an a
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('link',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        link: IORef[T.Any]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (link,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __repr__(self) -> str:  #34 (line in Coconut source)
        return "<Point>"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('link',))  #34 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

def fresh(x: _coconut_typevar_A_1) -> IO[Point[_coconut_typevar_A_1]]:  #37 (line in Coconut source)
    """
    fresh :: a -> IO (Point a)
    -- a new point, in a set of its own
    """  #41 (line in Coconut source)
    return (fmap)(Point, newIORef(_Info(1, x)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)

@do  #45 (line in Coconut source)
async def repr(point: Point[_coconut_typevar_A_2]) -> IO[Point[_coconut_typevar_A_2]]:  #46 (line in Coconut source)
    """
    repr :: Point a -> IO (Point a)
    -- the same point for everything that's in the set. Points on the way to it
    --  are changed to go there directly.
    """  #51 (line in Coconut source)
    link = await readIORef(point.link)  #52 (line in Coconut source)
    _coconut_case_match_to_0 = link  #53 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_match_set_name_to = _coconut_sentinel  #54 (line in Coconut source)
        to = _coconut_sentinel  #54 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Joined):  #54 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Joined and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Joined, '_Joined', 1)  #54 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #54 (line in Coconut source)
            _coconut_match_set_name_to = _coconut_match_temp_0[0]  #54 (line in Coconut source)
            _coconut_case_match_check_0 = True  #54 (line in Coconut source)
    if _coconut_case_match_check_0:  #54 (line in Coconut source)
        to = _coconut_match_set_name_to  #54 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
        found = await repr(to)  #55 (line in Coconut source)
        await writeIORef(point.link, _Joined(found))  #56 (line in Coconut source)
        return pure(found)  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        return pure(point)  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(repr)  #45 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)

@do  #62 (line in Coconut source)
async def descriptor(point: Point[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #63 (line in Coconut source)
    """
    descriptor :: Point a -> IO a
    -- of the set that the point is in
    """  #67 (line in Coconut source)
    return pure((await readIORef((await repr(point)).link)).descriptor)  #68 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(descriptor)  #62 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def setDescriptor(point: Point[_coconut_typevar_A_4], x: _coconut_typevar_A_4) -> IO[Unit]:  #71 (line in Coconut source)
    """
    setDescriptor :: Point a -> a -> IO ()
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(modifyDescriptor)(point, const(x))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDescriptor)  #71 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #79 (line in Coconut source)

@do  #78 (line in Coconut source)
async def modifyDescriptor(point: Point[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> IO[Unit]:  #79 (line in Coconut source)
    """
    modifyDescriptor :: Point a -> (a -> a) -> IO ()
    """  #82 (line in Coconut source)
    link = (await repr(point)).link  #83 (line in Coconut source)
    return modifyIORef(link, lambda info: _Info(info.weight, func(info.descriptor)))  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDescriptor)  #78 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def union(p1: Point[_coconut_typevar_A_6], p2: Point[_coconut_typevar_A_6]) -> IO[Unit]:  #87 (line in Coconut source)
    """
    union :: Point a -> Point a -> IO ()
    -- joins the sets that two points are in, with the second one's descriptor
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(union_)(p1, p2, lambda _, x: IO.__pure__(x))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #87 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #96 (line in Coconut source)

@do  #95 (line in Coconut source)
async def union_(p1: Point[_coconut_typevar_A_7], p2: Point[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_A_7], IO[_coconut_typevar_A_7]]) -> IO[Unit]:  #96 (line in Coconut source)
    """
    union' :: Point a -> Point a -> (a -> a -> IO a) -> IO ()
    -- with a function that makes the new descriptor, if they were apart
    """  #100 (line in Coconut source)
    a = await repr(p1)  #101 (line in Coconut source)
    b = await repr(p2)  #102 (line in Coconut source)
    if a == b:  #103 (line in Coconut source)
        return pure(())  #104 (line in Coconut source)
    else:  #105 (line in Coconut source)
        x = await readIORef(a.link)  #106 (line in Coconut source)
        y = await readIORef(b.link)  #107 (line in Coconut source)
        info = _Info(x.weight + y.weight, await func(x.descriptor, y.descriptor))  #108 (line in Coconut source)
        larger, smaller = (a, b) if x.weight >= y.weight else (b, a)  #109 (line in Coconut source)
        await writeIORef(smaller.link, _Joined(larger))  #110 (line in Coconut source)
        return writeIORef(larger.link, info)  #111 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #95 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def equivalent(p1: Point[T.Any], p2: Point[T.Any]) -> IO[bool]:  #114 (line in Coconut source)
    """
    equivalent :: Point a -> Point a -> IO Bool
    -- if they're in the same set
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)((_coconut.operator.eq), repr(p1), repr(p2))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalent)  #114 (line in Coconut source)


def redundant(point: Point[T.Any]) -> IO[bool]:  #122 (line in Coconut source)
    """
    redundant :: Point a -> IO Bool
    -- if another point is the one that represents its set
    """  #126 (line in Coconut source)
    return (fmap)(lambda link: (isinstance)(link, _Joined), readIORef(point.link))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redundant)  #122 (line in Coconut source)


__all__ = [  #130 (line in Coconut source)
    "Point",  #131 (line in Coconut source)
    "fresh",  #132 (line in Coconut source)
    "repr",  #133 (line in Coconut source)
    "union",  #134 (line in Coconut source)
    "union_",  #135 (line in Coconut source)
    "equivalent",  #136 (line in Coconut source)
    "redundant",  #137 (line in Coconut source)
    "descriptor",  #138 (line in Coconut source)
    "setDescriptor",  #139 (line in Coconut source)
    "modifyDescriptor"]  #140 (line in Coconut source)
