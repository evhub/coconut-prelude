#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x22f52ed5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/Bin2D.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.Bin2D: bins in two dimensions, for pairs of values.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import liftA2  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _ABOVE  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import binEq  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import convertBin  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import fromIndex  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import inRange  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import nBins  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import toIndex  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #20 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import readBin  #20 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #21 (line in Coconut source)
from prelude.typevars import Ta  #22 (line in Coconut source)
from prelude.typevars import Tb  #22 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Bin2D(_coconut.typing.Tuple['_coconut_typevar_X_0', '_coconut_typevar_Y_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #25 (line in Coconut source)
        __match_args__ = ('binX', 'binY')  #25 (line in Coconut source)
        def __new__(cls, binX: '_coconut_typevar_X_0', binY: '_coconut_typevar_Y_0'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def binX(self) -> '_coconut_typevar_X_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def binY(self) -> '_coconut_typevar_Y_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Bin2D(_coconut.NamedTuple("Bin2D", [("binX", '_coconut_typevar_X_0'), ("binY", '_coconut_typevar_Y_0')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T.Any, T.Any])  #25 (line in Coconut source)
class Bin2D(_coconut_data_fields_Bin2D[_coconut_typevar_X_0, _coconut_typevar_Y_0], Bin[_coconut.Annotated['(_coconut.tuple[T.Any, T.Any])', _coconut_type_expr_0]], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #25 (line in Coconut source)
    """
    data Bin2D binX binY = Bin2D {binX :: binX, binY :: binY}
    """  #28 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('binX', 'binY')  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        binX: _coconut_typevar_X_0  #25 (line in Coconut source)
        binY: _coconut_typevar_Y_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (binX, binY,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    def __toIndex__(self, x: (_coconut.typing.Tuple[T.Any, T.Any])) -> int:  #30 (line in Coconut source)
        _coconut_where_bx_0, _coconut_where_by_0 = _axes(self)  #36 (line in Coconut source)
        _coconut_where_nx_0, _coconut_where_ny_0 = nBins2D(self)  #37 (line in Coconut source)
        _coconut_where_ix_0, _coconut_where_iy_0 = toIndex(_coconut_where_bx_0, x[0]), toIndex(_coconut_where_by_0, x[1])  #38 (line in Coconut source)

        return (_ABOVE if not 0 <=  #31 (line in Coconut source)
            _coconut_where_ix_0 < _coconut_where_nx_0 else -1 if _coconut_where_iy_0 < 0  #32 (line in Coconut source)
            else _ABOVE if _coconut_where_iy_0 >= _coconut_where_ny_0 else _coconut_where_ix_0 + _coconut_where_iy_0 * _coconut_where_nx_0)  #33 (line in Coconut source)


    def __fromIndex__(self, i: int) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #40 (line in Coconut source)
        _coconut_where_bx_1, _coconut_where_by_1 = _axes(self)  #42 (line in Coconut source)
        _coconut_where_ix_1, _coconut_where_iy_1 = toIndex2D(self, i)  #43 (line in Coconut source)

        return (fromIndex(_coconut_where_bx_1, _coconut_where_ix_1), fromIndex(_coconut_where_by_1, _coconut_where_iy_1))  #41 (line in Coconut source)


    def __nBins__(self) -> int:  #45 (line in Coconut source)
        _coconut_where_nx_1, _coconut_where_ny_1 = nBins2D(self)  #46 (line in Coconut source)

        return _coconut_where_nx_1 * _coconut_where_ny_1  #45 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __inRange__(self, x: (_coconut.typing.Tuple[T.Any, T.Any])) -> bool:  #48 (line in Coconut source)
        _coconut_where_bx_2, _coconut_where_by_2 = _axes(self)  #50 (line in Coconut source)

        if TYPE_CHECKING:  #49 (line in Coconut source)
            return inRange(_coconut_where_bx_2, x[0]) and inRange(_coconut_where_by_2, x[1])  #49 (line in Coconut source)
        else:  #49 (line in Coconut source)
            _coconut_tail_operand_0 = inRange(_coconut_where_bx_2, x[0])  #49 (line in Coconut source)
            if not _coconut_tail_operand_0:  #49 (line in Coconut source)
                return _coconut_tail_operand_0  #49 (line in Coconut source)
            return _coconut_tail_call_of(inRange)(_coconut_where_by_2, x[1])  #49 (line in Coconut source)



    @_coconut_tco  #52 (line in Coconut source)
    def __binEq__(self, other: T.Any) -> bool:  #52 (line in Coconut source)
        _coconut_where_bx_3, _coconut_where_by_3 = _axes(self)  #54 (line in Coconut source)

        if TYPE_CHECKING:  #53 (line in Coconut source)
            return binEq(_coconut_where_bx_3, other.binX) and binEq(_coconut_where_by_3, other.binY)  #53 (line in Coconut source)
        else:  #53 (line in Coconut source)
            _coconut_tail_operand_1 = binEq(_coconut_where_bx_3, other.binX)  #53 (line in Coconut source)
            if not _coconut_tail_operand_1:  #53 (line in Coconut source)
                return _coconut_tail_operand_1  #53 (line in Coconut source)
            return _coconut_tail_call_of(binEq)(_coconut_where_by_3, other.binY)  #53 (line in Coconut source)



    def __show__(self) -> str:  #56 (line in Coconut source)
        return f"# Bin2D\n# X\n{show(self.binX)}# Y\n{show(self.binY)}"  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __readBin__(x: T.Any, y: T.Any) -> ReadPrec[T.Any]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(keyword("Bin2D")  #61 (line in Coconut source)
            .__bind__(lambda _: keyword("X"))  #62 (line in Coconut source)
            .__bind__)(lambda _: liftA2(  #63 (line in Coconut source)
                Bin2D, readBin(x), keyword("Y").__bind__(lambda _: readBin(y))))  #64 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __convertBin__(b: T.Any, x: T.Any, y: T.Any) -> Bin2D[T.Any, T.Any]:  #69 (line in Coconut source)
        """Either of the axes, or both, as another type of bins."""  #70 (line in Coconut source)
        return Bin2D(  #71 (line in Coconut source)
            b.binX if type(b.binX) is x else convertBin(x, b.binX),  #72 (line in Coconut source)
            b.binY if type(b.binY) is y else convertBin(y, b.binY))  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('binX', 'binY'))  #71 (line in Coconut source)

def _axes(b: Bin2D[T.Any, T.Any]) -> (_coconut.typing.Tuple[Bin[T.Any], Bin[T.Any]]):  #77 (line in Coconut source)
    return (b.binX, b.binY)  #77 (line in Coconut source)


# infixr 5 ><


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_axes)  #77 (line in Coconut source)


def _coconut_op_U3e_U3c(bx: Ta, by: Tb) -> Bin2D[Ta, Tb]:  #84 (line in Coconut source)
    """
    (><) :: binX -> binY -> Bin2D binX binY
    """  #87 (line in Coconut source)
    return Bin2D(bx, by)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #84 (line in Coconut source)


def toIndex2D(b: Bin2D[T.Any, T.Any], i: int) -> (_coconut.typing.Tuple[int, int]):  #91 (line in Coconut source)
    """
    toIndex2D :: Bin binX => Bin2D binX binY -> Int -> (Int, Int)
    -- a bin's index on both axes
    """  #95 (line in Coconut source)
    _coconut_where_iy_2, _coconut_where_ix_2 = divmod(i, nBins(b.binX))  #97 (line in Coconut source)


    return (_coconut_where_ix_2, _coconut_where_iy_2)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIndex2D)  #91 (line in Coconut source)


def nBins2D(b: Bin2D[T.Any, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #100 (line in Coconut source)
    """
    nBins2D :: (Bin bx, Bin by) => Bin2D bx by -> (Int, Int)
    """  #103 (line in Coconut source)
    return (nBins(b.binX), nBins(b.binY))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nBins2D)  #100 (line in Coconut source)


_coconut_typevar_Z_0 = _coconut.typing.TypeVar("_coconut_typevar_Z_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def _as_many(name: str, old: T.Any, new: _coconut_typevar_Z_0) -> _coconut_typevar_Z_0:  #107 (line in Coconut source)
    if nBins(T.cast(T.Any, new)) == nBins(old):  #108 (line in Coconut source)
        return new  #108 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{name}: the new bins are of a different number")  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_many)  #107 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_Z_1 = _coconut.typing.TypeVar("_coconut_typevar_Z_1", infer_variance=True)  #113 (line in Coconut source)

def fmapBinX(f: _coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_Z_1], b: Bin2D[_coconut_typevar_X_1, _coconut_typevar_Y_1]) -> Bin2D[_coconut_typevar_Z_1, _coconut_typevar_Y_1]:  #113 (line in Coconut source)
    """
    fmapBinX :: (Bin bx, Bin bx') => (bx -> bx') -> Bin2D bx by -> Bin2D bx' by
    """  #116 (line in Coconut source)
    return Bin2D(_as_many("fmapBinX", b.binX, f(b.binX)), b.binY)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapBinX)  #113 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_Y_2 = _coconut.typing.TypeVar("_coconut_typevar_Y_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_Z_2 = _coconut.typing.TypeVar("_coconut_typevar_Z_2", infer_variance=True)  #120 (line in Coconut source)

def fmapBinY(f: _coconut.typing.Callable[[_coconut_typevar_Y_2], _coconut_typevar_Z_2], b: Bin2D[_coconut_typevar_X_2, _coconut_typevar_Y_2]) -> Bin2D[_coconut_typevar_X_2, _coconut_typevar_Z_2]:  #120 (line in Coconut source)
    """
    fmapBinY :: (Bin by, Bin by') => (by -> by') -> Bin2D bx by -> Bin2D bx by'
    """  #123 (line in Coconut source)
    return Bin2D(b.binX, _as_many("fmapBinY", b.binY, f(b.binY)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapBinY)  #120 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "Bin2D", "_coconut_op_U3e_U3c",  #128 (line in Coconut source)
    "nBins2D",  #130 (line in Coconut source)
    "toIndex2D",  #131 (line in Coconut source)
    "fmapBinX",  #132 (line in Coconut source)
    "fmapBinY"]  #133 (line in Coconut source)
