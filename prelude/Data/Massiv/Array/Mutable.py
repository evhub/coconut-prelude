#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf38ae234

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Array/Mutable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Mutable: arrays that can be changed, by actions in IO.

    @do
    async def sieve(n: int) -> IO[Array[int, bool]]:
        marr = await newMArray(n, True)
        await write_(marr, 0, False)
        return freezeS(marr)

What ends in M (writeM, swapM, …) raises an IndexOutOfBoundsException if there's nothing at an
index, which the others tell by what they return, or ignore if they end in an underscore.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Map import imapIO  #20 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import B  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import computeAs  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import IndexOutOfBoundsException  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import isSafeIndex  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import pushed  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Representation  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Seq  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeElementsMismatchException  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeMismatchException  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import SomeSize  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import toDims  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import toLinearIndex  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import toSz  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import unconsSz  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #21 (line in Coconut source)


class Uninitialized(Exception):  #46 (line in Coconut source)
    """data Uninitialized: what reading an element of a boxed array raises that was never written"""  #47 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #50 (line in Coconut source)
class MArray(_coconut.typing.Generic[_coconut_typevar_Ix_0, _coconut_typevar_E_0]):  #50 (line in Coconut source)
    """
    data family MArray s r ix e
    -- an array that can be changed. Its slices share its elements
    """  #54 (line in Coconut source)

    def __init__(  #56 (line in Coconut source)
        self,  #57 (line in Coconut source)
        representation: Representation,  #58 (line in Coconut source)
        size: Sz,  #59 (line in Coconut source)
        buffer: T.List[T.Any],  #60 (line in Coconut source)
        start: int=0):  #61 (line in Coconut source)
        self.representation = representation  #63 (line in Coconut source)
        self.size = size  #64 (line in Coconut source)
        self._buffer = buffer  #65 (line in Coconut source)
        self._start = start  #66 (line in Coconut source)


    def place(self, ix: _coconut_typevar_Ix_0) -> int:  #68 (line in Coconut source)
        return self._start + toLinearIndex(self.size, ix)  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def checked(self, ix: _coconut_typevar_Ix_0) -> int:  #70 (line in Coconut source)
        """Where an index is, if it's safe."""  #71 (line in Coconut source)
        if not isSafeIndex(self.size, ix):  #72 (line in Coconut source)
            raise IndexOutOfBoundsException(self.size, ix)  #73 (line in Coconut source)
        return _coconut_tail_call_of(self.place)(ix)  #74 (line in Coconut source)


    def get(self, place: int) -> _coconut_typevar_E_0:  #76 (line in Coconut source)
        found = self._buffer[place]  #77 (line in Coconut source)
        if found is Uninitialized:  #78 (line in Coconut source)
            raise Uninitialized()  #79 (line in Coconut source)
        return found  #80 (line in Coconut source)


    def put(self, place: int, x: T.Any) -> None:  #82 (line in Coconut source)
        self._buffer[place] = x  # NOQA (arrays that can be changed are what this is for)  #83 (line in Coconut source)


    def values(self) -> T.List[_coconut_typevar_E_0]:  #85 (line in Coconut source)
        stop = self._start + self.size.totalElem  #86 (line in Coconut source)
        found = self._buffer[self._start:stop]  #87 (line in Coconut source)
        if any((x is Uninitialized for x in found)):  #88 (line in Coconut source)
            raise Uninitialized()  #89 (line in Coconut source)
        return found  #90 (line in Coconut source)


    def __repr__(self) -> str:  #92 (line in Coconut source)
        return f"<MArray {self.representation} ({self.size})>"  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

if TYPE_CHECKING:  #95 (line in Coconut source)
    _Mutable = _coconut.TypeAliasType("_Mutable", 'MArray[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _Mutable = _coconut_type_alias('_Mutable', 'MArray[T.Any, T.Any]', _coconut.globals())  #95 (line in Coconut source)



def sizeOfMArray(marr: _Mutable) -> Sz:  #98 (line in Coconut source)
    return marr.size  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeOfMArray)  #98 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def newMArray(sz: SomeSize, x: _coconut_typevar_E_1, rep: Representation=B) -> IO[MArray[T.Any, _coconut_typevar_E_1]]:  #101 (line in Coconut source)
    """
    newMArray :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> e -> m (MArray (PrimState m) r ix e)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MArray(rep, toSz(sz), [x,] * toSz(sz).totalElem))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMArray)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def newMArray_(sz: SomeSize, rep: Representation=B) -> IO[_Mutable]:  #108 (line in Coconut source)
    """
    newMArray' :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> m (MArray (PrimState m) r ix e)
    -- full of zeros, or of nothing at all if it's boxed
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(newMArray)(sz, Uninitialized if rep.name.startswith("B") else 0, rep)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMArray_)  #108 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def thaw(arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_E_2]) -> IO[MArray[_coconut_typevar_Ix_1, _coconut_typevar_E_2]]:  #116 (line in Coconut source)
    """
    thaw :: (Manifest r e, Index ix, MonadIO m) => Array r ix e -> m (MArray RealWorld r ix e)
    -- a copy, which can be changed
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MArray(  #121 (line in Coconut source)
        arr.representation if arr.isManifest else B,  #122 (line in Coconut source)
        arr.size,  #123 (line in Coconut source)
        list(computeAs(B, arr).values)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #116 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def freeze(comp: Comp, marr: MArray[_coconut_typevar_Ix_2, _coconut_typevar_E_3]) -> IO[Array[_coconut_typevar_Ix_2, _coconut_typevar_E_3]]:  #128 (line in Coconut source)
    """
    freeze :: (Manifest r e, Index ix, MonadIO m) => Comp -> MArray RealWorld r ix e -> m (Array r ix e)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: manifest(marr.representation, comp, marr.size, marr.values()))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #128 (line in Coconut source)


_coconut_typevar_Ix_3 = _coconut.typing.TypeVar("_coconut_typevar_Ix_3", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def thawS(arr: Array[_coconut_typevar_Ix_3, _coconut_typevar_E_4]) -> IO[MArray[_coconut_typevar_Ix_3, _coconut_typevar_E_4]]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(thaw)(arr)  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawS)  #135 (line in Coconut source)


_coconut_typevar_Ix_4 = _coconut.typing.TypeVar("_coconut_typevar_Ix_4", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def freezeS(marr: MArray[_coconut_typevar_Ix_4, _coconut_typevar_E_5]) -> IO[Array[_coconut_typevar_Ix_4, _coconut_typevar_E_5]]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(freeze)(Seq(), marr)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeS)  #136 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def makeMArray(  #139 (line in Coconut source)
    sz: SomeSize,  #140 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_E_6]],  #141 (line in Coconut source)
    rep: Representation=B  #142 (line in Coconut source)
    ) -> IO[MArray[T.Any, _coconut_typevar_E_6]]:  #143 (line in Coconut source)
    """
    makeMArray :: (PrimMonad m, MonadUnliftIO m, Index ix, Manifest r e) => Comp -> Sz ix -> (ix -> m e) -> m (MArray (PrimState m) r ix e)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MArray(rep, toSz(sz), [unIO(func(ix)) for ix in indices(sz)]))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeMArray)  #139 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def resizeMArrayM(sz: SomeSize, marr: _Mutable) -> IO[_Mutable]:  #150 (line in Coconut source)
    """
    resizeMArrayM :: (Manifest r e, Index ix', Index ix, MonadThrow m) => Sz ix' -> MArray s r ix e -> m (MArray s r ix' e)
    -- the same elements, which are still shared
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_resized, toSz(sz), marr))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resizeMArrayM)  #150 (line in Coconut source)


def _resized(sz: Sz, marr: _Mutable) -> _Mutable:  #158 (line in Coconut source)
    if sz.totalElem != marr.size.totalElem:  #159 (line in Coconut source)
        raise SizeElementsMismatchException(marr.size, sz)  #160 (line in Coconut source)
    return MArray(marr.representation, sz, marr._buffer, marr._start)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #158 (line in Coconut source)


def outerSliceMArray_(marr: _Mutable, i: int) -> _Mutable:  #164 (line in Coconut source)
    """A row of a matrix, or what there is in any outer dimension, which shares its elements."""  #165 (line in Coconut source)
    n, rest = unconsSz(marr.size)  #166 (line in Coconut source)
    if not isSafeIndex(n, i):  #167 (line in Coconut source)
        raise IndexOutOfBoundsException(n, i)  #168 (line in Coconut source)
    return MArray(  #169 (line in Coconut source)
        marr.representation, rest, marr._buffer, marr._start + i * rest.totalElem)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerSliceMArray_)  #164 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def outerSliceMArrayM(marr: _Mutable, i: int) -> IO[_Mutable]:  #174 (line in Coconut source)
    """
    outerSliceMArrayM :: (MonadThrow m, Index (Lower ix), Index ix, Manifest r e) => MArray s r ix e -> Ix1 -> m (MArray s r (Lower ix) e)
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: outerSliceMArray_(marr, i))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerSliceMArrayM)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def outerSlicesMArray(comp: Comp, marr: _Mutable) -> Vector[_Mutable]:  #181 (line in Coconut source)
    """
    outerSlicesMArray :: (Index (Lower ix), Index ix, Manifest r e) => Comp -> MArray s r ix e -> Vector D (MArray s r (Lower ix) e)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(comp, toDims(marr.size.unSz)[0], _coconut_partial(outerSliceMArray_, marr))  #185 (line in Coconut source)


# Single elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerSlicesMArray)  #181 (line in Coconut source)


_coconut_typevar_Ix_5 = _coconut.typing.TypeVar("_coconut_typevar_Ix_5", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def read(marr: MArray[_coconut_typevar_Ix_5, _coconut_typevar_E_7], ix: _coconut_typevar_Ix_5) -> IO[Maybe[_coconut_typevar_E_7]]:  #191 (line in Coconut source)
    """
    read :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> ix -> m (Maybe e)
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(marr.get(marr.place(ix))) if isSafeIndex(marr.size, ix) else nothing)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #191 (line in Coconut source)


_coconut_typevar_Ix_6 = _coconut.typing.TypeVar("_coconut_typevar_Ix_6", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def readM(marr: MArray[_coconut_typevar_Ix_6, _coconut_typevar_E_8], ix: _coconut_typevar_Ix_6) -> IO[_coconut_typevar_E_8]:  #198 (line in Coconut source)
    """
    readM :: (Manifest r e, Index ix, PrimMonad m, MonadThrow m) => MArray (PrimState m) r ix e -> ix -> m e
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: marr.get(marr.checked(ix)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readM)  #198 (line in Coconut source)


_coconut_typevar_Ix_7 = _coconut.typing.TypeVar("_coconut_typevar_Ix_7", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def write(marr: MArray[_coconut_typevar_Ix_7, _coconut_typevar_E_9], ix: _coconut_typevar_Ix_7, x: _coconut_typevar_E_9) -> IO[bool]:  #205 (line in Coconut source)
    """
    write :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> ix -> e -> m Bool
    -- whether there's such an index
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #210 (line in Coconut source)
        lambda: marr.put(marr.place(ix), x) is None if isSafeIndex(  #211 (line in Coconut source)
            marr.size, ix  #212 (line in Coconut source)
        ) else False)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #205 (line in Coconut source)


_coconut_typevar_Ix_8 = _coconut.typing.TypeVar("_coconut_typevar_Ix_8", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def write_(marr: MArray[_coconut_typevar_Ix_8, _coconut_typevar_E_10], ix: _coconut_typevar_Ix_8, x: _coconut_typevar_E_10) -> IO[Unit]:  #217 (line in Coconut source)
    """
    write_ :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> ix -> e -> m ()
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(write(marr, ix, x).__fmap__)(const(()))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_)  #217 (line in Coconut source)


_coconut_typevar_Ix_9 = _coconut.typing.TypeVar("_coconut_typevar_Ix_9", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def writeM(marr: MArray[_coconut_typevar_Ix_9, _coconut_typevar_E_11], ix: _coconut_typevar_Ix_9, x: _coconut_typevar_E_11) -> IO[Unit]:  #224 (line in Coconut source)
    """
    writeM :: (Manifest r e, Index ix, PrimMonad m, MonadThrow m) => MArray (PrimState m) r ix e -> ix -> e -> m ()
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := marr.put(marr.checked(ix), x)) is None else __coconut_none_coalesce_0__))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeM)  #224 (line in Coconut source)


_coconut_typevar_Ix_10 = _coconut.typing.TypeVar("_coconut_typevar_Ix_10", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def modifyM(marr: MArray[_coconut_typevar_Ix_10, _coconut_typevar_E_12], func: _coconut.typing.Callable[[_coconut_typevar_E_12], IO[_coconut_typevar_E_12]], ix: _coconut_typevar_Ix_10) -> IO[_coconut_typevar_E_12]:  #231 (line in Coconut source)
    """
    modifyM :: (Manifest r e, Index ix, PrimMonad m, MonadThrow m) => MArray (PrimState m) r ix e -> (e -> m e) -> ix -> m e
    -- what there was before
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _modified(marr, func, marr.checked(ix)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM)  #231 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #239 (line in Coconut source)

def _modified(marr: MArray[T.Any, _coconut_typevar_E_13], func: _coconut.typing.Callable[[_coconut_typevar_E_13], IO[_coconut_typevar_E_13]], place: int) -> _coconut_typevar_E_13:  #239 (line in Coconut source)
    before = marr.get(place)  #240 (line in Coconut source)
    marr.put(place, unIO(func(before)))  #241 (line in Coconut source)
    return before  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modified)  #239 (line in Coconut source)


_coconut_typevar_Ix_11 = _coconut.typing.TypeVar("_coconut_typevar_Ix_11", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def modify(marr: MArray[_coconut_typevar_Ix_11, _coconut_typevar_E_14], func: _coconut.typing.Callable[[_coconut_typevar_E_14], IO[_coconut_typevar_E_14]], ix: _coconut_typevar_Ix_11) -> IO[Maybe[_coconut_typevar_E_14]]:  #245 (line in Coconut source)
    """
    modify :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> (e -> m e) -> ix -> m (Maybe e)
    """  #248 (line in Coconut source)
    if isSafeIndex(marr.size, ix):  #251 (line in Coconut source)
        return _coconut_tail_call_of(modifyM(marr, func, ix).__fmap__)(Just)  #250 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #245 (line in Coconut source)


_coconut_typevar_Ix_12 = _coconut.typing.TypeVar("_coconut_typevar_Ix_12", infer_variance=True)  #256 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def modify_(marr: MArray[_coconut_typevar_Ix_12, _coconut_typevar_E_15], func: _coconut.typing.Callable[[_coconut_typevar_E_15], IO[_coconut_typevar_E_15]], ix: _coconut_typevar_Ix_12) -> IO[Unit]:  #256 (line in Coconut source)
    return _coconut_tail_call_of(modify(marr, func, ix).__fmap__)(const(()))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify_)  #256 (line in Coconut source)


_coconut_typevar_Ix_13 = _coconut.typing.TypeVar("_coconut_typevar_Ix_13", infer_variance=True)  #260 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def modifyM_(marr: MArray[_coconut_typevar_Ix_13, _coconut_typevar_E_16], func: _coconut.typing.Callable[[_coconut_typevar_E_16], IO[_coconut_typevar_E_16]], ix: _coconut_typevar_Ix_13) -> IO[Unit]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(modifyM(marr, func, ix).__fmap__)(const(()))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM_)  #260 (line in Coconut source)


_coconut_typevar_Ix_14 = _coconut.typing.TypeVar("_coconut_typevar_Ix_14", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def swapM(marr: MArray[_coconut_typevar_Ix_14, _coconut_typevar_E_17], i: _coconut_typevar_Ix_14, j: _coconut_typevar_Ix_14) -> IO[(_coconut.typing.Tuple[_coconut_typevar_E_17, _coconut_typevar_E_17])]:  #264 (line in Coconut source)
    """
    swapM :: (Manifest r e, Index ix, PrimMonad m, MonadThrow m) => MArray (PrimState m) r ix e -> ix -> ix -> m (e, e)
    -- what there was at both places
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _swapped(marr, marr.checked(i), marr, marr.checked(j)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapM)  #264 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #272 (line in Coconut source)

def _swapped(a: MArray[T.Any, _coconut_typevar_E_18], i: int, b: MArray[T.Any, _coconut_typevar_E_18], j: int) -> (_coconut.typing.Tuple[_coconut_typevar_E_18, _coconut_typevar_E_18]):  #272 (line in Coconut source)
    x, y = a.get(i), b.get(j)  #273 (line in Coconut source)
    a.put(i, y)  #274 (line in Coconut source)
    b.put(j, x)  #275 (line in Coconut source)
    return (x, y)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #272 (line in Coconut source)


_coconut_typevar_Ix_15 = _coconut.typing.TypeVar("_coconut_typevar_Ix_15", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def swap(marr: MArray[_coconut_typevar_Ix_15, _coconut_typevar_E_19], i: _coconut_typevar_Ix_15, j: _coconut_typevar_Ix_15) -> IO[Maybe[(_coconut.typing.Tuple[_coconut_typevar_E_19, _coconut_typevar_E_19])]]:  #279 (line in Coconut source)
    """
    swap :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> ix -> ix -> m (Maybe (e, e))
    """  #282 (line in Coconut source)
    if isSafeIndex(marr.size, i) and isSafeIndex(marr.size, j):  #285 (line in Coconut source)
        return _coconut_tail_call_of(swapM(marr, i, j).__fmap__)(Just)  #284 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #279 (line in Coconut source)


_coconut_typevar_Ix_16 = _coconut.typing.TypeVar("_coconut_typevar_Ix_16", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def swap_(marr: MArray[_coconut_typevar_Ix_16, _coconut_typevar_E_20], i: _coconut_typevar_Ix_16, j: _coconut_typevar_Ix_16) -> IO[Unit]:  #290 (line in Coconut source)
    return _coconut_tail_call_of(swap(marr, i, j).__fmap__)(const(()))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap_)  #290 (line in Coconut source)


_coconut_typevar_Ix_17 = _coconut.typing.TypeVar("_coconut_typevar_Ix_17", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def swapM_(marr: MArray[_coconut_typevar_Ix_17, _coconut_typevar_E_21], i: _coconut_typevar_Ix_17, j: _coconut_typevar_Ix_17) -> IO[Unit]:  #294 (line in Coconut source)
    return _coconut_tail_call_of(swapM(marr, i, j).__fmap__)(const(()))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapM_)  #294 (line in Coconut source)


_coconut_typevar_Ix_18 = _coconut.typing.TypeVar("_coconut_typevar_Ix_18", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def zipSwapM_(start: _coconut_typevar_Ix_18, a: MArray[_coconut_typevar_Ix_18, _coconut_typevar_E_22], b: MArray[_coconut_typevar_Ix_18, _coconut_typevar_E_22]) -> IO[Unit]:  #298 (line in Coconut source)
    """
    zipSwapM_ :: (MonadPrim s m, Manifest r2 e, Manifest r1 e, Index ix) => ix -> MArray s r1 ix e -> MArray s r2 ix e -> m ()
    -- swaps what two arrays have at the same places, from an index on
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mapM_(lambda ix: IO(lambda: _swapped(a, a.place(ix), b, b.place(ix))), [  #303 (line in Coconut source)
        ix for ix in indices(a.size)  #304 (line in Coconut source)
        if isSafeIndex(b.size, ix)  #305 (line in Coconut source)
        and all((i >= k for i, k in zip(toDims(ix), toDims(start))))]),  #306 (line in Coconut source)
        (lambda _: IO(lambda: ())))  #307 (line in Coconut source)


# Going through all of them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSwapM_)  #298 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def iforPrimM_(marr: _Mutable, func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]) -> IO[Unit]:  #313 (line in Coconut source)
    """
    iforPrimM_ :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> (ix -> e -> m ()) -> m ()
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda ix: (bind)(readM(marr, ix), _coconut_partial(func, ix)), list(indices(marr.size)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforPrimM_)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def iforPrimM(marr: _Mutable, func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]) -> IO[Unit]:  #320 (line in Coconut source)
    """
    iforPrimM :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> (ix -> e -> m e) -> m ()
    -- changes each element to what an action gives for it
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(lambda ix: modifyM_(marr, _coconut_partial(func, ix), ix), list(indices(marr.size)))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforPrimM)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def forPrimM(marr: _Mutable, func: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[Unit]:  #328 (line in Coconut source)
    """
    forPrimM :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> (e -> m e) -> m ()
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(iforPrimM)(marr, lambda _, x: func(x))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forPrimM)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def forPrimM_(marr: _Mutable, func: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[Unit]:  #335 (line in Coconut source)
    """
    forPrimM_ :: (Manifest r e, Index ix, PrimMonad m) => MArray (PrimState m) r ix e -> (e -> m ()) -> m ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(iforPrimM_)(marr, lambda _, x: func(x))  #339 (line in Coconut source)


# Arrays from actions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forPrimM_)  #335 (line in Coconut source)


_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #345 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def createArrayS(  #345 (line in Coconut source)
    sz: SomeSize,  #346 (line in Coconut source)
    action: _coconut.typing.Callable[[MArray[T.Any, _coconut_typevar_E_23]], IO[_coconut_typevar_A_0]],  #347 (line in Coconut source)
    rep: Representation=B  #348 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Array[T.Any, _coconut_typevar_E_23]])]:  #349 (line in Coconut source)
    """
    createArrayS :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> (MArray (PrimState m) r ix e -> m a) -> m (a, Array r ix e)
    -- what an action writes into a new array, and the action's result
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMArray_(sz, rep), (lambda marr:  #354 (line in Coconut source)
        ((bind)(action(marr), (lambda x: freezeS(marr).__fmap__(_coconut_partial((_coconut_comma_op), x)))))))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createArrayS)  #345 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def createArrayS_(  #359 (line in Coconut source)
    sz: SomeSize,  #360 (line in Coconut source)
    action: _coconut.typing.Callable[[_Mutable], IO[T.Any]],  #361 (line in Coconut source)
    rep: Representation=B  #362 (line in Coconut source)
    ) -> IO[Array[T.Any, T.Any]]:  #363 (line in Coconut source)
    return _coconut_tail_call_of(createArrayS(sz, action, rep).__fmap__)(_coconut.operator.itemgetter((1)))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createArrayS_)  #359 (line in Coconut source)


_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #366 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def makeLoadArrayS(  #366 (line in Coconut source)
    sz: SomeSize,  #367 (line in Coconut source)
    x: _coconut_typevar_E_24,  #368 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut_typevar_E_24], IO[bool]]], IO[T.Any]]  #369 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_24]:  #370 (line in Coconut source)
    """
    makeLoadArrayS :: Index ix => Sz ix -> e -> (forall m. Monad m => (ix -> e -> m Bool) -> m ()) -> Array DL ix e
    -- x everywhere, except where an action writes something else, by way of a function that it gets
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), sz, lambda: (  #375 (line in Coconut source)
        unIO(  #376 (line in Coconut source)
            (bind)(  #378 (line in Coconut source)
            newMArray(sz, x),  #377 (line in Coconut source)
            (lambda marr: (bind)(func(_coconut_partial(write, marr)), (lambda _: freezeS(marr)))))  #378 (line in Coconut source)
        ).values))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLoadArrayS)  #366 (line in Coconut source)


_coconut_typevar_Ix_19 = _coconut.typing.TypeVar("_coconut_typevar_Ix_19", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def withMArrayS(  #383 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_19, _coconut_typevar_E_25],  #384 (line in Coconut source)
    action: _coconut.typing.Callable[[MArray[_coconut_typevar_Ix_19, _coconut_typevar_E_25]], IO[_coconut_typevar_A_1]]  #385 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_1, Array[_coconut_typevar_Ix_19, _coconut_typevar_E_25]])]:  #386 (line in Coconut source)
    """
    withMArrayS :: (Manifest r e, Index ix, PrimMonad m) => Array r ix e -> (MArray (PrimState m) r ix e -> m a) -> m (a, Array r ix e)
    -- an array with the changes that an action makes
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of((bind))(thawS(arr),  #391 (line in Coconut source)
        (lambda marr: (bind)(action(marr), (lambda x: freezeS(marr).__fmap__(_coconut_partial((_coconut_comma_op), x))))))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMArrayS)  #383 (line in Coconut source)


_coconut_typevar_Ix_20 = _coconut.typing.TypeVar("_coconut_typevar_Ix_20", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def withMArrayS_(  #396 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_20, _coconut_typevar_E_26],  #397 (line in Coconut source)
    action: _coconut.typing.Callable[[MArray[_coconut_typevar_Ix_20, _coconut_typevar_E_26]], IO[T.Any]]  #398 (line in Coconut source)
    ) -> IO[Array[_coconut_typevar_Ix_20, _coconut_typevar_E_26]]:  #399 (line in Coconut source)
    return _coconut_tail_call_of(withMArrayS(arr, action).__fmap__)(_coconut.operator.itemgetter((1)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMArrayS_)  #396 (line in Coconut source)


_coconut_typevar_E_27 = _coconut.typing.TypeVar("_coconut_typevar_E_27", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def generateArray(  #402 (line in Coconut source)
    comp: Comp,  #403 (line in Coconut source)
    sz: SomeSize,  #404 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_E_27]]  #405 (line in Coconut source)
    ) -> IO[Array[T.Any, _coconut_typevar_E_27]]:  #406 (line in Coconut source)
    """
    generateArray :: (MonadUnliftIO m, Manifest r e, Index ix) => Comp -> Sz ix -> (ix -> m e) -> m (Array r ix e)
    -- several actions run at a time if comp says so
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(imapIO)(lambda ix, _: func(ix), pulled(comp, sz, const(())))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateArray)  #402 (line in Coconut source)


_coconut_typevar_E_28 = _coconut.typing.TypeVar("_coconut_typevar_E_28", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def generateArrayS(sz: SomeSize, func: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_E_28]]) -> IO[Array[T.Any, _coconut_typevar_E_28]]:  #414 (line in Coconut source)
    """
    generateArrayS :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> (ix -> m e) -> m (Array r ix e)
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(generateArray)(Seq(), sz, func)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateArrayS)  #414 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #421 (line in Coconut source)
_coconut_typevar_E_29 = _coconut.typing.TypeVar("_coconut_typevar_E_29", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def unfoldrPrimM(  #421 (line in Coconut source)
    sz: SomeSize,  #422 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2], IO[(_coconut.typing.Tuple[_coconut_typevar_E_29, _coconut_typevar_A_2])]],  #423 (line in Coconut source)
    acc:  #424 (line in Coconut source)
    _coconut_typevar_A_2) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, Array[T.Any, _coconut_typevar_E_29]])]:  #425 (line in Coconut source)
    """
    unfoldrPrimM :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> (a -> m (e, a)) -> a -> m (a, Array r ix e)
    """  #428 (line in Coconut source)
    if TYPE_CHECKING:  #429 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((last, manifest(B, Seq(), sz, xs))) for [last, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #430 (line in Coconut source)
    else:  #429 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #429 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_match_set_name_last = _coconut.unmatched  #429 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #429 (line in Coconut source)
                last = _coconut.unmatched  #430 (line in Coconut source)
                xs = _coconut.unmatched  #430 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #430 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #429 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #429 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #429 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_0[0]  #429 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_0[1]  #429 (line in Coconut source)
            if _coconut_match_kwargs:  #429 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)
            last = _coconut_match_set_name_last  #429 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #429 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #429 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((last, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
            return (last, manifest(B, Seq(), sz, xs))  #430 (line in Coconut source)

    return _coconut_tail_call_of(_unfolded(sz, func, acc).__fmap__)(  #429 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((last, manifest(B, Seq(), sz, xs))) for [last, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrPrimM)  #421 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_E_30 = _coconut.typing.TypeVar("_coconut_typevar_E_30", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def unfoldrPrimM_(  #434 (line in Coconut source)
    sz: SomeSize,  #435 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3], IO[(_coconut.typing.Tuple[_coconut_typevar_E_30, _coconut_typevar_A_3])]], acc:  #436 (line in Coconut source)
    _coconut_typevar_A_3) -> IO[Array[T.Any, _coconut_typevar_E_30]]:  #438 (line in Coconut source)
    return _coconut_tail_call_of(unfoldrPrimM(sz, func, acc).__fmap__)(_coconut.operator.itemgetter((1)))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrPrimM_)  #434 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #441 (line in Coconut source)
_coconut_typevar_E_31 = _coconut.typing.TypeVar("_coconut_typevar_E_31", infer_variance=True)  #441 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def unfoldlPrimM(  #441 (line in Coconut source)
    sz: SomeSize,  #442 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_E_31])]],  #443 (line in Coconut source)
    acc:  #444 (line in Coconut source)
    _coconut_typevar_A_4) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_4, Array[T.Any, _coconut_typevar_E_31]])]:  #445 (line in Coconut source)
    """
    unfoldlPrimM :: (Manifest r e, Index ix, PrimMonad m) => Sz ix -> (a -> m (a, e)) -> a -> m (a, Array r ix e)
    -- starts with the last element
    """  #449 (line in Coconut source)
    if TYPE_CHECKING:  #450 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((last, manifest(B, Seq(), sz, xs[::-1]))) for [last, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #451 (line in Coconut source)
    else:  #450 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #450 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_match_set_name_last = _coconut.unmatched  #450 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #450 (line in Coconut source)
                last = _coconut.unmatched  #451 (line in Coconut source)
                xs = _coconut.unmatched  #451 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #450 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #450 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #450 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_1[0]  #450 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_1[1]  #450 (line in Coconut source)
            if _coconut_match_kwargs:  #450 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((last, xs))', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
            last = _coconut_match_set_name_last  #450 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #450 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #450 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((last, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)
            return (last, manifest(B, Seq(), sz, xs[::-1]))  #451 (line in Coconut source)

    return _coconut_tail_call_of(_unfolded(sz, lambda x: func(x).__fmap__(_coconut.operator.itemgetter((_coconut.slice(None, None, -1)))), acc).__fmap__)(  #450 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((last, manifest(B, Seq(), sz, xs[::-1]))) for [last, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlPrimM)  #441 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #455 (line in Coconut source)
_coconut_typevar_E_32 = _coconut.typing.TypeVar("_coconut_typevar_E_32", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #455 (line in Coconut source)
def unfoldlPrimM_(  #455 (line in Coconut source)
    sz: SomeSize,  #456 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_E_32])]], acc:  #457 (line in Coconut source)
    _coconut_typevar_A_5) -> IO[Array[T.Any, _coconut_typevar_E_32]]:  #459 (line in Coconut source)
    return _coconut_tail_call_of(unfoldlPrimM(sz, func, acc).__fmap__)(_coconut.operator.itemgetter((1)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlPrimM_)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _unfolded(  #462 (line in Coconut source)
    sz: SomeSize,  #463 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #464 (line in Coconut source)
    acc: T.Any  #465 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #466 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: list(scan(  #467 (line in Coconut source)
        (lambda last, _: unIO(func(last[1]))),  #468 (line in Coconut source)
        range(toSz(sz).totalElem),  #469 (line in Coconut source)
        T.cast(T.Any, (None, acc))  #470 (line in Coconut source)
        ))).__fmap__)(lambda found: (found[-1][1], [x for x, _ in found[1:]]))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfolded)  #462 (line in Coconut source)


_coconut_typevar_E_33 = _coconut.typing.TypeVar("_coconut_typevar_E_33", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def unstablePartitionM(marr: MArray[int, _coconut_typevar_E_33], pred: _coconut.typing.Callable[[_coconut_typevar_E_33], IO[bool]]) -> IO[int]:  #474 (line in Coconut source)
    """
    unstablePartitionM :: (Manifest r e, PrimMonad m) => MVector (PrimState m) r e -> (e -> m Bool) -> m Ix1
    -- moves the elements that a condition holds for to the start, and gives how many there are
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _partitioned(marr, pred, 0, marr.size.totalElem))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unstablePartitionM)  #474 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _partitioned(marr: _Mutable, pred: _coconut.typing.Callable[[T.Any], IO[bool]], start: int, stop: int) -> int:  #482 (line in Coconut source)
    """Swaps the first element that should be later with the last one that shouldn't."""  #483 (line in Coconut source)
    _coconut_where_holds_0 = lambda i: unIO(pred(marr.get(marr.place(i))))  #490 (line in Coconut source)
    _coconut_where_first_0 = next((i for i in range(start, stop) if not _coconut_where_holds_0(i)), None)  #491 (line in Coconut source)
    _coconut_where_last_0 = next((  #492 (line in Coconut source)
            i  #494 (line in Coconut source)
            for i in range(stop - 1, stop if _coconut_where_first_0 is None else _coconut_where_first_0, -1)  #495 (line in Coconut source)
            if _coconut_where_holds_0(i)),  #496 (line in Coconut source)
        None)  #498 (line in Coconut source)


    if _coconut_where_first_0 is None:  #485 (line in Coconut source)
        return start  #485 (line in Coconut source)
    if _coconut_where_last_0 is None:  #484 (line in Coconut source)
        return _coconut_where_first_0  #484 (line in Coconut source)
    if TYPE_CHECKING:  #484 (line in Coconut source)
        return _swapped(marr, marr.place(_coconut_where_first_0), marr, marr.place(_coconut_where_last_0)) and _partitioned(marr, pred, _coconut_where_first_0 + 1, _coconut_where_last_0)  #487 (line in Coconut source)
    else:  #487 (line in Coconut source)
        _coconut_tail_operand_0 = _swapped(marr, marr.place(_coconut_where_first_0), marr, marr.place(_coconut_where_last_0))  #487 (line in Coconut source)
        if not _coconut_tail_operand_0:  #488 (line in Coconut source)
            return _coconut_tail_operand_0  #488 (line in Coconut source)
        return _coconut_tail_call_of(_partitioned)(marr, pred, _coconut_where_first_0 + 1, _coconut_where_last_0)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_partitioned)  #482 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def computeInto(marr: _Mutable, arr: Array[T.Any, T.Any]) -> IO[Unit]:  #502 (line in Coconut source)
    """
    computeInto :: (Load r' ix' e, Manifest r e, Index ix, MonadIO m) => MArray RealWorld r ix e -> Array r' ix' e -> m ()
    -- writes all elements of one array over those of another
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_computed_into, marr, arr))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeInto)  #502 (line in Coconut source)


def _computed_into(marr: _Mutable, arr: Array[T.Any, T.Any]) -> Unit:  #510 (line in Coconut source)
    if arr.size.totalElem != marr.size.totalElem:  #511 (line in Coconut source)
        raise SizeMismatchException(arr.size, marr.size)  #512 (line in Coconut source)
    values = list(computeAs(B, arr).values)  #513 (line in Coconut source)
    marr._buffer[marr._start:marr._start + len(values)] = values  # NOQA (see put)  #514 (line in Coconut source)
    return ()  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_computed_into)  #510 (line in Coconut source)


__all__ = [  #518 (line in Coconut source)
    "computeInto",  #519 (line in Coconut source)
    "createArrayS",  #520 (line in Coconut source)
    "createArrayS_",  #521 (line in Coconut source)
    "forPrimM",  #522 (line in Coconut source)
    "forPrimM_",  #523 (line in Coconut source)
    "freeze",  #524 (line in Coconut source)
    "freezeS",  #525 (line in Coconut source)
    "generateArray",  #526 (line in Coconut source)
    "generateArrayS",  #527 (line in Coconut source)
    "iforPrimM",  #528 (line in Coconut source)
    "iforPrimM_",  #529 (line in Coconut source)
    "makeLoadArrayS",  #530 (line in Coconut source)
    "makeMArray",  #531 (line in Coconut source)
    "MArray",  #532 (line in Coconut source)
    "modify",  #533 (line in Coconut source)
    "modify_",  #534 (line in Coconut source)
    "modifyM",  #535 (line in Coconut source)
    "modifyM_",  #536 (line in Coconut source)
    "newMArray",  #537 (line in Coconut source)
    "newMArray_",  #538 (line in Coconut source)
    "outerSliceMArray_",  #539 (line in Coconut source)
    "outerSliceMArrayM",  #540 (line in Coconut source)
    "outerSlicesMArray",  #541 (line in Coconut source)
    "read",  #542 (line in Coconut source)
    "readM",  #543 (line in Coconut source)
    "resizeMArrayM",  #544 (line in Coconut source)
    "sizeOfMArray",  #545 (line in Coconut source)
    "swap",  #546 (line in Coconut source)
    "swap_",  #547 (line in Coconut source)
    "swapM",  #548 (line in Coconut source)
    "swapM_",  #549 (line in Coconut source)
    "thaw",  #550 (line in Coconut source)
    "thawS",  #551 (line in Coconut source)
    "unfoldlPrimM",  #552 (line in Coconut source)
    "unfoldlPrimM_",  #553 (line in Coconut source)
    "unfoldrPrimM",  #554 (line in Coconut source)
    "unfoldrPrimM_",  #555 (line in Coconut source)
    "Uninitialized",  #556 (line in Coconut source)
    "unstablePartitionM",  #557 (line in Coconut source)
    "withMArrayS",  #558 (line in Coconut source)
    "withMArrayS_",  #559 (line in Coconut source)
    "write",  #560 (line in Coconut source)
    "write_",  #561 (line in Coconut source)
    "writeM",  #562 (line in Coconut source)
    "zipSwapM_"]  #563 (line in Coconut source)
