#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0d42801

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Brick/Types/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Types.Common: places, and the four edges of things.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Control.Lens.Lens import field  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    class _coconut_data_fields_Location(_coconut.data_ops, _coconut.NamedTuple("Location", [("column", 'int'), ("row", 'int')])):  #12 (line in Coconut source)
        pass  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_data_fields_Location = _coconut.NamedTuple("Location", [("column", 'int'), ("row", 'int')])  #12 (line in Coconut source)
@deriving(Read)  #11 (line in Coconut source)
class Location(_coconut_data_fields_Location):  #12 (line in Coconut source)
    """
    newtype Location = Location {loc :: (Int, Int)}; instance Monoid Location
    -- how far to the right, and how far down
    """  #16 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('column', 'row')  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        column: int  #12 (line in Coconut source)
        row: int  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (column, row,) = _coconut.data_field_getters(2)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    @property  #18 (line in Coconut source)
    def loc(self) -> (_coconut.typing.Tuple[int, int]):  #19 (line in Coconut source)
        return (self.column, self.row)  #19 (line in Coconut source)


    @staticmethod  #21 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def __mempty__() -> Location:  #22 (line in Coconut source)
        return _coconut_tail_call_of(Location)(0, 0)  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __mappend__(self, other: Location) -> Location:  #24 (line in Coconut source)
        return _coconut_tail_call_of(Location)(  #24 (line in Coconut source)
            self.column + other.column, self.row + other.row)  #25 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __add__(self, other: Location) -> Location:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #28 (line in Coconut source)


    #: origin :: Location

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('column', 'row'))  #28 (line in Coconut source)

origin = Location(0, 0)  #32 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Edges(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('eTop', 'eBottom', 'eLeft', 'eRight')  #36 (line in Coconut source)
        def __new__(cls, eTop: '_coconut_typevar_A_0', eBottom: '_coconut_typevar_A_0', eLeft: '_coconut_typevar_A_0', eRight: '_coconut_typevar_A_0'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def eTop(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def eBottom(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def eLeft(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def eRight(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Edges(_coconut.NamedTuple("Edges", [("eTop", '_coconut_typevar_A_0'), ("eBottom", '_coconut_typevar_A_0'), ("eLeft", '_coconut_typevar_A_0'), ("eRight", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
@deriving(Read)  #35 (line in Coconut source)
class Edges(_coconut_data_fields_Edges[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """data Edges a = Edges {eTop, eBottom, eLeft, eRight :: a} -- instance Monad Edges"""  #37 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('eTop', 'eBottom', 'eLeft', 'eRight')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        eTop: _coconut_typevar_A_0  #36 (line in Coconut source)
        eBottom: _coconut_typevar_A_0  #36 (line in Coconut source)
        eLeft: _coconut_typevar_A_0  #36 (line in Coconut source)
        eRight: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eTop, eBottom, eLeft, eRight,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __fmap__(  #39 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Edges[_coconut_typevar_B_0]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(Edges)(  #39 (line in Coconut source)
            func(self.eTop), func(self.eBottom), func(self.eLeft), func(self.eRight))  #40 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Edges[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(Edges)(x, x, x, x)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __ap__(self, other: Edges[T.Any]) -> Edges[T.Any]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(zipEdges)(call, self, other)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Edges[_coconut_typevar_B_2]]) -> Edges[_coconut_typevar_B_2]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Edges)(  #48 (line in Coconut source)
            func(self.eTop).eTop,  #49 (line in Coconut source)
            func(self.eBottom).eBottom,  #50 (line in Coconut source)
            func(self.eLeft).eLeft,  #51 (line in Coconut source)
            func(self.eRight).eRight)  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eTop', 'eBottom', 'eLeft', 'eRight'))  #48 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def zipEdges(func: _coconut.typing.Callable[..., _coconut_typevar_A_1], *edges: Edges[T.Any]) -> Edges[_coconut_typevar_A_1]:  #56 (line in Coconut source)
    """The results of calling a function with each edge of several (which is liftA2, liftA3, …)."""  #57 (line in Coconut source)
    return _coconut_tail_call_of(Edges)(  #58 (line in Coconut source)
        func(*(e.eTop for e in edges)),  #59 (line in Coconut source)
        func(*(e.eBottom for e in edges)),  #60 (line in Coconut source)
        func(*(e.eLeft for e in edges)),  #61 (line in Coconut source)
        func(*(e.eRight for e in edges)))  #62 (line in Coconut source)


#: eTopL, eBottomL, eLeftL, eRightL :: Lens' (Edges a) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipEdges)  #56 (line in Coconut source)


eTopL = field("eTop")  #67 (line in Coconut source)
eBottomL = field("eBottom")  #68 (line in Coconut source)
eLeftL = field("eLeft")  #69 (line in Coconut source)
eRightL = field("eRight")  #70 (line in Coconut source)


@deriving(Read)  #73 (line in Coconut source)
class BorderStyle(_coconut.NamedTuple("BorderStyle", [("bsCornerTL", 'str'), ("bsCornerTR", 'str'), ("bsCornerBR", 'str'), ("bsCornerBL", 'str'), ("bsIntersectFull", 'str'), ("bsIntersectL", 'str'), ("bsIntersectR", 'str'), ("bsIntersectT", 'str'), ("bsIntersectB", 'str'), ("bsHorizontal", 'str'), ("bsVertical", 'str')])):  #74 (line in Coconut source)
    """
    data BorderStyle = BorderStyle {bsCornerTL, bsCornerTR, bsCornerBR, bsCornerBL, bsIntersectFull,
        bsIntersectL, bsIntersectR, bsIntersectT, bsIntersectB, bsHorizontal, bsVertical :: Char}
    """  #90 (line in Coconut source)


    #: unicode, defaultBorderStyle :: BorderStyle
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('bsCornerTL', 'bsCornerTR', 'bsCornerBR', 'bsCornerBL', 'bsIntersectFull', 'bsIntersectL', 'bsIntersectR', 'bsIntersectT', 'bsIntersectB', 'bsHorizontal', 'bsVertical')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        bsCornerTL: str  #74 (line in Coconut source)
        bsCornerTR: str  #74 (line in Coconut source)
        bsCornerBR: str  #74 (line in Coconut source)
        bsCornerBL: str  #74 (line in Coconut source)
        bsIntersectFull: str  #74 (line in Coconut source)
        bsIntersectL: str  #74 (line in Coconut source)
        bsIntersectR: str  #74 (line in Coconut source)
        bsIntersectT: str  #74 (line in Coconut source)
        bsIntersectB: str  #74 (line in Coconut source)
        bsHorizontal: str  #74 (line in Coconut source)
        bsVertical: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bsCornerTL, bsCornerTR, bsCornerBR, bsCornerBL, bsIntersectFull, bsIntersectL, bsIntersectR, bsIntersectT, bsIntersectB, bsHorizontal, bsVertical,) = _coconut.data_field_getters(11)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bsCornerTL', 'bsCornerTR', 'bsCornerBR', 'bsCornerBL', 'bsIntersectFull', 'bsIntersectL', 'bsIntersectR', 'bsIntersectT', 'bsIntersectB', 'bsHorizontal', 'bsVertical'))  #74 (line in Coconut source)

unicode = BorderStyle(*"┌┐┘└┼├┤┬┴─│")  #94 (line in Coconut source)
defaultBorderStyle = unicode  #95 (line in Coconut source)


__all__ = [  #98 (line in Coconut source)
    "BorderStyle",  #99 (line in Coconut source)
    "unicode",  #100 (line in Coconut source)
    "defaultBorderStyle",  #101 (line in Coconut source)
    "Location",  #102 (line in Coconut source)
    "origin",  #103 (line in Coconut source)
    "Edges",  #104 (line in Coconut source)
    "zipEdges",  #105 (line in Coconut source)
    "eTopL",  #106 (line in Coconut source)
    "eBottomL",  #107 (line in Coconut source)
    "eLeftL",  #108 (line in Coconut source)
    "eRightL"]  #109 (line in Coconut source)
