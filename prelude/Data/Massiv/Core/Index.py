#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80e1549f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Core/Index.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Core.Index: the sizes and indices of arrays.

An index is an int for a vector, and a tuple of ints for arrays with more
dimensions, such as (row, column) for a matrix: Haskell's i :. j. A size is a Sz, which has
as many numbers, but where a size is an argument, the ints do too:

    Sz(2, 3).totalElem == 6
    toLinearIndex(Sz(2, 3), (1, 0)) == 3

Dimensions are numbered from the inner one, which is 1: for a matrix, 1 goes along a row, and 2
goes from row to row.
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



import math as _math  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.show import showParen  #20 (line in Coconut source)
from prelude.base.show import showsPrec  #20 (line in Coconut source)
from prelude.base.show import showString  #20 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    Ix0 = _coconut.TypeAliasType("Ix0", '(_coconut.typing.Tuple[()])')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Ix0 = _coconut_type_alias('Ix0', '(_coconut.typing.Tuple[()])', _coconut.globals())  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Ix = _coconut.TypeAliasType("Ix", 'T.Any')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Ix = _coconut_type_alias('Ix', 'T.Any', _coconut.globals())  #25 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    Ix1 = _coconut.TypeAliasType("Ix1", 'int')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Ix1 = _coconut_type_alias('Ix1', 'int', _coconut.globals())  #26 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    Ix2 = _coconut.TypeAliasType("Ix2", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Ix2 = _coconut_type_alias('Ix2', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Ix3 = _coconut.TypeAliasType("Ix3", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Ix3 = _coconut_type_alias('Ix3', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #28 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Ix4 = _coconut.TypeAliasType("Ix4", '(_coconut.typing.Tuple[int, int, int, int])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Ix4 = _coconut_type_alias('Ix4', '(_coconut.typing.Tuple[int, int, int, int])', _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    Ix5 = _coconut.TypeAliasType("Ix5", '(_coconut.typing.Tuple[int, int, int, int, int])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Ix5 = _coconut_type_alias('Ix5', '(_coconut.typing.Tuple[int, int, int, int, int])', _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    Dims = _coconut.TypeAliasType("Dims", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Dims = _coconut_type_alias('Dims', 'T.Tuple[int, ...]', _coconut.globals())  #31 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    Dim = _coconut.TypeAliasType("Dim", 'int')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Dim = _coconut_type_alias('Dim', 'int', _coconut.globals())  #32 (line in Coconut source)



if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_items_Sz(_coconut.typing.Tuple['int', ...]):  #36 (line in Coconut source)
        pass  #36 (line in Coconut source)
    class _coconut_data_fields_Sz(_coconut_data_items_Sz, _coconut.data_fields):  #36 (line in Coconut source)
        __match_args__ = ()  #36 (line in Coconut source)
        def __new__(cls, *dims: 'int'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def dims(self) -> '_coconut.typing.Tuple[int, ...]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_data_fields_Sz = _coconut.NamedTuple("Sz", [("dims", '_coconut.typing.Tuple[int, ...]')])  #36 (line in Coconut source)
    _coconut_data_fields_Sz.dims = _coconut.data_star_field_getter(0, "dims")  #36 (line in Coconut source)
@deriving(Ord)  #35 (line in Coconut source)
class Sz(_coconut_data_fields_Sz):  #36 (line in Coconut source)
    """
    newtype Sz ix
    -- the size of an array, along each dimension. What's less than 0 is 0
    """  #40 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_starred = True  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        __match_args__ = ()  #36 (line in Coconut source)

    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        dims: _coconut.typing.Tuple[int, ...]  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    _coconut_data_star_field = "dims"  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        def __repr__(self):  #36 (line in Coconut source)
            return self.__class__.__name__ + "(*dims=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #36 (line in Coconut source)
        @_coconut.classmethod  #36 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #36 (line in Coconut source)
            return new(cls, iterable)  #36 (line in Coconut source)
        def _asdict(self):  #36 (line in Coconut source)
            return _coconut.OrderedDict([("dims", _coconut_tuple_getitem(self, _coconut_all_fields))])  #36 (line in Coconut source)
        def _replace(_self, **kwds):  #36 (line in Coconut source)
            result = _self._make(kwds.pop("dims", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #36 (line in Coconut source)
            if kwds:  #36 (line in Coconut source)
                raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(_coconut.list(kwds)))  #36 (line in Coconut source)
            return result  #36 (line in Coconut source)

    def __new__(cls, *dims: int) -> T.Self:  #42 (line in Coconut source)
        return makedata(cls, *(max(0, n) for n in dims))  # type: ignore  #43 (line in Coconut source)


    @property  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def totalElem(self) -> int:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_math.prod)(tuple(self))  #46 (line in Coconut source)


    @property  #48 (line in Coconut source)
    def dimensions(self) -> int:  #49 (line in Coconut source)
        return len(tuple(self))  #49 (line in Coconut source)


    @property  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def unSz(self) -> T.Any:  #52 (line in Coconut source)
        """The size as an index: an int for a vector's, or else a tuple."""  #53 (line in Coconut source)
        return _coconut_tail_call_of(fromDims)(tuple(self))  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 0, showString(  #57 (line in Coconut source)
            f"Sz1 {tuple(self)[0]}"  #58 (line in Coconut source)
            if self.dimensions == 1  #59 (line in Coconut source)
            else f"Sz ({_shown(tuple(self))})"))  #60 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __repr__(self) -> str:  #63 (line in Coconut source)
        return _coconut_tail_call_of(self.__showsPrec__(0))("")  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dims',))  #63 (line in Coconut source)

def _shown(dims: Dims) -> str:  #66 (line in Coconut source)
    return "" if not dims else " :. ".join([" :> ".join(_coconut.map(str, dims[:-1])), str(dims[-1])])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #66 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    SomeSize = _coconut.TypeAliasType("SomeSize", '_coconut.typing.Union[Sz, int, Dims]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    SomeSize = _coconut_type_alias('SomeSize', '_coconut.typing.Union[Sz, int, Dims]', _coconut.globals())  #70 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def toSz(sz: SomeSize) -> Sz:  #73 (line in Coconut source)
        """A size from what can stand for one."""  #73 (line in Coconut source)

        if _coconut.isinstance(sz, Sz):  #76 (line in Coconut source)
            _coconut_case_sz_0 = sz  #76 (line in Coconut source)
            return _coconut_case_sz_0  #76 (line in Coconut source)
        if _coconut.isinstance(sz, int):  #77 (line in Coconut source)
            n = sz  #77 (line in Coconut source)
            return Sz(n)  #77 (line in Coconut source)
        dims = sz  #78 (line in Coconut source)
        return Sz(*dims)  #78 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 sz', {"sz": 'SomeSize', "return": 'Sz'})  #73 (line in Coconut source)
    def toSz(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """A size from what can stand for one."""  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("sz" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sz")  #76 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Sz):  #76 (line in Coconut source)
                    _coconut_match_set_name_sz = _coconut_match_temp_0  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                sz = _coconut_match_set_name_sz  #76 (line in Coconut source)

                return sz  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #77 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, int):  #77 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                n = _coconut_match_set_name_n  #77 (line in Coconut source)

                return _coconut_tail_call_of(Sz)(n)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("dims" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("dims")  #78 (line in Coconut source)
                _coconut_match_set_name_dims = _coconut_match_temp_2  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                dims = _coconut_match_set_name_dims  #78 (line in Coconut source)

                return _coconut_tail_call_of(Sz)(*dims)  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSz', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




def toDims(ix: T.Any) -> Dims:  #81 (line in Coconut source)
    return (ix,) if (_coconut.isinstance)(ix, int) else tuple(ix)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDims)  #81 (line in Coconut source)


def fromDims(dims: Dims) -> T.Any:  #84 (line in Coconut source)
    """The index that has these numbers."""  #85 (line in Coconut source)
    return dims[0] if len(dims) == 1 else dims  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDims)  #84 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def Sz1(n: int) -> Sz:  #89 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(n)  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Sz1)  #89 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def Sz2(m: int, n: int) -> Sz:  #90 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(m, n)  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Sz2)  #90 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def Sz3(l: int, m: int, n: int) -> Sz:  #91 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(l, m, n)  #91 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Sz3)  #91 (line in Coconut source)


class MassivException(Exception):  #97 (line in Coconut source)
    """What's wrong with a size or an index, as in Haskell."""  #98 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #100 (line in Coconut source)
        return type(self) is type(other) and self.args == T.cast(Exception, other).args  #101 (line in Coconut source)


    def __hash__(self) -> int:  #103 (line in Coconut source)
        return hash((type(self), self.args))  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class IndexException(MassivException):  #106 (line in Coconut source)
    """data IndexException"""  #107 (line in Coconut source)


class IndexZeroException(IndexException):  #110 (line in Coconut source)
    def __str__(self) -> str:  #111 (line in Coconut source)
        return f"a step of {_at(self.args[0])}"  #111 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #111 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

class IndexDimensionException(IndexException):  #114 (line in Coconut source)
    def __str__(self) -> str:  #115 (line in Coconut source)
        return f"(Dim {self.args[1]}) for {_at(self.args[0])}"  #115 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

class IndexOutOfBoundsException(IndexException):  #118 (line in Coconut source)
    def __str__(self) -> str:  #119 (line in Coconut source)
        return f"{_at(self.args[1])} is not safe for ({self.args[0]})"  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #119 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _at(ix: T.Any) -> str:  #122 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec(1, ix))("")  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #122 (line in Coconut source)


class SizeException(MassivException):  #125 (line in Coconut source)
    """data SizeException"""  #126 (line in Coconut source)


class SizeMismatchException(SizeException):  #129 (line in Coconut source)
    def __str__(self) -> str:  #130 (line in Coconut source)
        return f"({self.args[0]}) vs ({self.args[1]})"  #130 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #130 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #130 (line in Coconut source)

class SizeElementsMismatchException(SizeException):  #133 (line in Coconut source)
    def __str__(self) -> str:  #134 (line in Coconut source)
        return f"({self.args[0]}) vs ({self.args[1]})"  #134 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #134 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #134 (line in Coconut source)

class SizeSubregionException(SizeException):  #137 (line in Coconut source)
    def __str__(self) -> str:  #138 (line in Coconut source)
        return f"({self.args[0]}) is too small for {_at(self.args[1])} ({self.args[2]})"  #139 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #139 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #139 (line in Coconut source)

class SizeEmptyException(SizeException):  #142 (line in Coconut source)
    def __str__(self) -> str:  #143 (line in Coconut source)
        return f"({self.args[0]}) corresponds to an empty array"  #143 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

class ShapeException(MassivException):  #146 (line in Coconut source)
    """data ShapeException"""  #147 (line in Coconut source)


class DimTooShortException(ShapeException):  #150 (line in Coconut source)
    def __str__(self) -> str:  #151 (line in Coconut source)
        return f"for (Dim {self.args[0]}): expected ({self.args[1]}), got ({self.args[2]})"  #152 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #152 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #152 (line in Coconut source)

class DimTooLongException(ShapeException):  #155 (line in Coconut source)
    def __str__(self) -> str:  #156 (line in Coconut source)
        return f"for (Dim {self.args[0]}): expected ({self.args[1]}), got ({self.args[2]})"  #157 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #157 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #157 (line in Coconut source)

def throwing(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #160 (line in Coconut source)
    """
    Haskell's two versions of a function: from one that raises an exception (whose name ends in
    an underscore here, for a prime), the one whose name ends in M, for any MonadThrow.
    """  #164 (line in Coconut source)

    @_coconut_tco  #166 (line in Coconut source)
    def safely(*args: T.Any) -> T.Any:  #166 (line in Coconut source)
        try:  #167 (line in Coconut source)
            return pure(func(*args))  #168 (line in Coconut source)
        except MassivException as exc:  #169 (line in Coconut source)
            return _coconut_tail_call_of(throwM)(exc)  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safely, None, lambda: {"T": lambda: T})  #166 (line in Coconut source)


    safely.__name__ = safely.__qualname__ = f"{func.__name__.rstrip('_')}M"  # NOQA (for help)  #172 (line in Coconut source)
    safely.__doc__ = func.__doc__  # NOQA (for help)  #173 (line in Coconut source)
    return safely  #174 (line in Coconut source)


# Sizes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwing)  #160 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def zeroSz(n: int) -> Sz:  #180 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*([0,] * n))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroSz)  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def oneSz(n: int) -> Sz:  #183 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*([1,] * n))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneSz)  #183 (line in Coconut source)


def isZeroSz(sz: SomeSize) -> bool:  #186 (line in Coconut source)
    """
    isZeroSz :: Index ix => Sz ix -> Bool
    -- whether there's nothing in an array of this size
    """  #190 (line in Coconut source)
    return 0 in tuple(toSz(sz))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZeroSz)  #186 (line in Coconut source)


def isNotZeroSz(sz: SomeSize) -> bool:  #194 (line in Coconut source)
    return not isZeroSz(sz)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotZeroSz)  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def liftSz(func: _coconut.typing.Callable[[int], int], sz: SomeSize) -> Sz:  #197 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*map(func, tuple(toSz(sz))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftSz)  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def liftSz2(func: _coconut.typing.Callable[[int, int], int], a: SomeSize, b: SomeSize) -> Sz:  #200 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*map(func, tuple(toSz(a)), tuple(toSz(b))))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftSz2)  #200 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def consSz(n: SomeSize, sz: SomeSize) -> Sz:  #204 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*tuple(toSz(n)), *tuple(toSz(sz)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consSz)  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def snocSz(sz: SomeSize, n: SomeSize) -> Sz:  #207 (line in Coconut source)
    return _coconut_tail_call_of(Sz)(*tuple(toSz(sz)), *tuple(toSz(n)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snocSz)  #207 (line in Coconut source)


def unconsSz(sz: SomeSize) -> (_coconut.typing.Tuple[Sz, Sz]):  #210 (line in Coconut source)
    _coconut_where_n_0, *_coconut_where_rest_0 = tuple(toSz(sz))  #212 (line in Coconut source)


    return (Sz(_coconut_where_n_0), Sz(*_coconut_where_rest_0))  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsSz)  #210 (line in Coconut source)


def unsnocSz(sz: SomeSize) -> (_coconut.typing.Tuple[Sz, Sz]):  #215 (line in Coconut source)
    *_coconut_where_rest_1, _coconut_where_n_1 = tuple(toSz(sz))  #217 (line in Coconut source)


    return (Sz(*_coconut_where_rest_1), Sz(_coconut_where_n_1))  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnocSz)  #215 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def setSz_(sz: SomeSize, dim: Dim, n: SomeSize) -> Sz:  #220 (line in Coconut source)
    return _coconut_tail_call_of(toSz)(  #220 (line in Coconut source)
        setDim_(toSz(sz).unSz, dim, toSz(n).unSz))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSz_)  #220 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def insertSz_(sz: SomeSize, dim: Dim, n: SomeSize) -> Sz:  #225 (line in Coconut source)
    return _coconut_tail_call_of(toSz)(insertDim_(toSz(sz).unSz, dim, toSz(n).unSz))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSz_)  #225 (line in Coconut source)


def pullOutSz_(sz: SomeSize, dim: Dim) -> (_coconut.typing.Tuple[Sz, Sz]):  #229 (line in Coconut source)
    _coconut_where_n_2, _coconut_where_rest_2 = pullOutDim_(toSz(sz).unSz, dim)  #231 (line in Coconut source)


    return (Sz(_coconut_where_n_2), toSz(_coconut_where_rest_2))  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pullOutSz_)  #229 (line in Coconut source)


setSzM = throwing(setSz_)  #234 (line in Coconut source)
insertSzM = throwing(insertSz_)  #235 (line in Coconut source)
pullOutSzM = throwing(pullOutSz_)  #236 (line in Coconut source)


# Indices:


@_coconut_tco  #242 (line in Coconut source)
def zeroIndex(n: int) -> T.Any:  #242 (line in Coconut source)
    return _coconut_tail_call_of(fromDims)((0,) * n)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroIndex)  #242 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def oneIndex(n: int) -> T.Any:  #243 (line in Coconut source)
    return _coconut_tail_call_of(fromDims)((1,) * n)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneIndex)  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def liftIndex(func: _coconut.typing.Callable[[int], int], ix: T.Any) -> T.Any:  #246 (line in Coconut source)
    return _coconut_tail_call_of((fromDims))(  #251 (line in Coconut source)
        (tuple)(  #250 (line in Coconut source)
        (map)(func,  #249 (line in Coconut source)
        (toDims)(ix))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIndex)  #246 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def liftIndex2(func: _coconut.typing.Callable[[int, int], int], a: T.Any, b: T.Any) -> T.Any:  #255 (line in Coconut source)
    return _coconut_tail_call_of(fromDims)(tuple(map(func, toDims(a), toDims(b))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIndex2)  #255 (line in Coconut source)


def isSafeIndex(sz: SomeSize, ix: T.Any) -> bool:  #259 (line in Coconut source)
    """
    isSafeIndex :: Index ix => Sz ix -> ix -> Bool
    """  #262 (line in Coconut source)
    _coconut_where_dims_0 = toSz(sz)  #266 (line in Coconut source)


    return _coconut_where_dims_0.dimensions == len(toDims(ix)) and all(  #263 (line in Coconut source)
        (0 <= i < n for i, n in zip(toDims(ix), tuple(_coconut_where_dims_0))))  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSafeIndex)  #259 (line in Coconut source)


def toLinearIndex(sz: SomeSize, ix: T.Any) -> int:  #269 (line in Coconut source)
    """
    toLinearIndex :: Index ix => Sz ix -> ix -> Int
    -- which element this is, if they're counted one row after another
    """  #273 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_lambda_0 = (lambda total, _coconut_lambda_arg_1: ([(total * n + i) for [i, n] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #275 (line in Coconut source)
    else:  #274 (line in Coconut source)
        @_coconut_match_params('2 total, _coconut_match_arg_1')  #274 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_set_name_total = _coconut.unmatched  #274 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #274 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #274 (line in Coconut source)
                total = _coconut.unmatched  #275 (line in Coconut source)
                i = _coconut.unmatched  #275 (line in Coconut source)
                n = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("total" not in _coconut_match_kwargs)):  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (total, (i, n))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            _coconut_match_set_name_total = _coconut_match_args[0]  #274 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1]  #274 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (total, (i, n))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_3[0]  #274 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_3[1]  #274 (line in Coconut source)
            if _coconut_match_kwargs:  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (total, (i, n))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            total = _coconut_match_set_name_total  #274 (line in Coconut source)
            i = _coconut_match_set_name_i  #274 (line in Coconut source)
            n = _coconut_match_set_name_n  #274 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #274 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (total, (i, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
            return total * n + i  #275 (line in Coconut source)

    return ix if (_coconut.isinstance)(ix, int) else reduce(  #274 (line in Coconut source)
        (((lambda total, _coconut_lambda_arg_1: ([(total * n + i) for [i, n] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(ix, tuple(toSz(sz))), 0)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLinearIndex)  #269 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def fromLinearIndex(sz: SomeSize, i: int) -> T.Any:  #279 (line in Coconut source)
    """
    fromLinearIndex :: Index ix => Sz ix -> Int -> ix
    """  #282 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, n')  #283 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #283 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #283 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #283 (line in Coconut source)
            rest = _coconut.unmatched  #284 (line in Coconut source)
            found = _coconut.unmatched  #284 (line in Coconut source)
            n = _coconut.unmatched  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs))):  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((rest, *found), n)', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
        if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((rest, *found), n)', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #283 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #283 (line in Coconut source)
        if not (_coconut.len(_coconut_match_temp_4) >= 1):  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((rest, *found), n)', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_match_temp_4[0]  #283 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_5  #283 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_temp_4[1:]  #283 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_match_temp_6  #283 (line in Coconut source)
        if _coconut_match_kwargs:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((rest, *found), n)', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
        found = _coconut_match_set_name_found  #283 (line in Coconut source)
        n = _coconut_match_set_name_n  #283 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #283 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest, *found), n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #283 (line in Coconut source)
        return (rest // n, rest % n, *found)  #284 (line in Coconut source)

    return _coconut_tail_call_of(fromDims)(reduce(  #283 (line in Coconut source)
        (_coconut_lambda_1),  #284 (line in Coconut source)
        tuple(toSz(sz))[:0:-1],  #285 (line in Coconut source)
        (i,)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinearIndex)  #279 (line in Coconut source)


def indices(sz: SomeSize) -> _coconut.typing.Iterable[T.Any]:  #290 (line in Coconut source)
    """All indices of an array of this size, in order."""  #291 (line in Coconut source)
    _coconut_where_dims_1 = tuple(toSz(sz))  #293 (line in Coconut source)


    return range(_coconut_where_dims_1[0]) if len(_coconut_where_dims_1) == 1 else cartesian_product(*map(range, _coconut_where_dims_1))  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(indices)  #290 (line in Coconut source)


def _place(ix: T.Any, dim: Dim, more: int=0) -> int:  #296 (line in Coconut source)
    """Where a dimension is in an index."""  #297 (line in Coconut source)
    if not 1 <= dim <= len(toDims(ix)) + more:  #298 (line in Coconut source)
        raise IndexDimensionException(ix, dim)  #299 (line in Coconut source)
    return len(toDims(ix)) - dim  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #296 (line in Coconut source)


def getDim_(ix: T.Any, dim: Dim) -> int:  #303 (line in Coconut source)
    return toDims(ix)[_place(ix, dim)]  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDim_)  #303 (line in Coconut source)


def setDim_(ix: T.Any, dim: Dim, n: int) -> T.Any:  #306 (line in Coconut source)
    return modifyDim_(ix, dim, const(n))[1]  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDim_)  #306 (line in Coconut source)


def modifyDim_(ix: T.Any, dim: Dim, func: _coconut.typing.Callable[[int], int]) -> (_coconut.typing.Tuple[int, T.Any]):  #309 (line in Coconut source)
    """
    modifyDim' :: Index ix => ix -> Dim -> (Int -> Int) -> (Int, ix)
    -- what there was along a dimension, and the index with what a function makes of it
    """  #313 (line in Coconut source)
    _coconut_where_i_0, _coconut_where_dims_2 = _place(ix, dim), toDims(ix)  #315 (line in Coconut source)


    return (_coconut_where_dims_2[_coconut_where_i_0], fromDims((*_coconut_where_dims_2[:_coconut_where_i_0], func(_coconut_where_dims_2[_coconut_where_i_0]), *_coconut_where_dims_2[_coconut_where_i_0 + 1:])))  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDim_)  #309 (line in Coconut source)


def pullOutDim_(ix: T.Any, dim: Dim) -> (_coconut.typing.Tuple[int, T.Any]):  #318 (line in Coconut source)
    """
    pullOutDim' :: Index ix => ix -> Dim -> (Int, Lower ix)
    """  #321 (line in Coconut source)
    _coconut_where_i_1, _coconut_where_dims_3 = _place(ix, dim), toDims(ix)  #323 (line in Coconut source)


    return (_coconut_where_dims_3[_coconut_where_i_1], fromDims((*_coconut_where_dims_3[:_coconut_where_i_1], *_coconut_where_dims_3[_coconut_where_i_1 + 1:])))  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pullOutDim_)  #318 (line in Coconut source)


def dropDim_(ix: T.Any, dim: Dim) -> T.Any:  #326 (line in Coconut source)
    return pullOutDim_(ix, dim)[1]  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDim_)  #326 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def insertDim_(ix: T.Any, dim: Dim, n: int) -> T.Any:  #329 (line in Coconut source)
    """
    insertDim' :: Index ix => Lower ix -> Dim -> Int -> ix
    """  #332 (line in Coconut source)
    _coconut_where_i_2, _coconut_where_dims_4 = _place(ix, dim, 1) + 1, toDims(ix)  #334 (line in Coconut source)


    return _coconut_tail_call_of(fromDims)((*_coconut_where_dims_4[:_coconut_where_i_2], n, *_coconut_where_dims_4[_coconut_where_i_2:]))  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertDim_)  #329 (line in Coconut source)


getDimM = throwing(getDim_)  #337 (line in Coconut source)
setDimM = throwing(setDim_)  #338 (line in Coconut source)
modifyDimM = throwing(modifyDim_)  #339 (line in Coconut source)
pullOutDimM = throwing(pullOutDim_)  #340 (line in Coconut source)
dropDimM = throwing(dropDim_)  #341 (line in Coconut source)
insertDimM = throwing(insertDim_)  #342 (line in Coconut source)


def headDim(ix: T.Any) -> int:  #345 (line in Coconut source)
    return toDims(ix)[0]  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(headDim)  #345 (line in Coconut source)


def lastDim(ix: T.Any) -> int:  #346 (line in Coconut source)
    return toDims(ix)[-1]  #346 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDim)  #346 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def tailDim(ix: T.Any) -> T.Any:  #347 (line in Coconut source)
    return _coconut_tail_call_of(fromDims)(toDims(ix)[1:])  #347 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailDim)  #347 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def initDim(ix: T.Any) -> T.Any:  #348 (line in Coconut source)
    return _coconut_tail_call_of(fromDims)(toDims(ix)[:-1])  #348 (line in Coconut source)


# Borders and strides:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initDim)  #348 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #354 (line in Coconut source)
class _coconut_union_Border(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0]):  #354 (line in Coconut source)
    """
    data Border e
    -- what's outside of an array, for the array 1 2 3 4:
    --  Fill(0):      0 0 0 0 | 1 2 3 4 | 0 0 0 0
    --  Wrap():       1 2 3 4 | 1 2 3 4 | 1 2 3 4
    --  Edge():       1 1 1 1 | 1 2 3 4 | 4 4 4 4
    --  Reflect():    4 3 2 1 | 1 2 3 4 | 4 3 2 1
    --  Continue():   1 4 3 2 | 1 2 3 4 | 3 2 1 4
    """  #363 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    if TYPE_CHECKING:  #354 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Border[_coconut.typing.Any]], ...]]'  #354 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Border[_coconut.typing.Any]]]'  #354 (line in Coconut source)
    else:  #354 (line in Coconut source)
        _coconut_union_variants = ('Fill', 'Wrap', 'Edge', 'Reflect', 'Continue')  #354 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Border = _coconut.class_named(_coconut_py_str('Border'))(_coconut_union_Border)  #354 (line in Coconut source)
if TYPE_CHECKING:  #364 (line in Coconut source)
    class _coconut_data_fields_Fill(_coconut.typing.Tuple['_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #364 (line in Coconut source)
        __match_args__ = ('x',)  #364 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_E_0'):  #364 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def x(self) -> '_coconut_typevar_E_0':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    class _coconut_data_fields_Fill(_coconut.NamedTuple("Fill", [("x", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #364 (line in Coconut source)
        __slots__ = ()  #364 (line in Coconut source)
class Fill(_coconut_union_Border[_coconut_typevar_E_0], _coconut_data_fields_Fill[_coconut_typevar_E_0], _coconut.union_variant):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('x',)  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        x: _coconut_typevar_E_0  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #364 (line in Coconut source)
class Wrap(_coconut_union_Border[_coconut_typevar_E_0], _coconut.collections.namedtuple("Wrap", ()), _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ()  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

class Edge(_coconut_union_Border[_coconut_typevar_E_0], _coconut.collections.namedtuple("Edge", ()), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ()  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)

class Reflect(_coconut_union_Border[_coconut_typevar_E_0], _coconut.collections.namedtuple("Reflect", ()), _coconut.union_variant):  #367 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ()  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)

class Continue(_coconut_union_Border[_coconut_typevar_E_0], _coconut.collections.namedtuple("Continue", ()), _coconut.union_variant):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ()  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)



if TYPE_CHECKING:  #354 (line in Coconut source)
    Border: _coconut.typing.TypeAlias = _coconut.typing.Union[Fill[_coconut_typevar_E_0], Wrap[_coconut_typevar_E_0], Edge[_coconut_typevar_E_0], Reflect[_coconut_typevar_E_0], Continue[_coconut_typevar_E_0]]  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    _coconut_union_Border.__union_variants__ = (Fill, Wrap, Edge, Reflect, Continue)  #354 (line in Coconut source)
    _coconut_union_Border.__union__ = _coconut_union_Border  #354 (line in Coconut source)
    Border = _coconut_union_Border  #354 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def handleBorderIndex(  #371 (line in Coconut source)
    border: Border[_coconut_typevar_E_1],  #372 (line in Coconut source)
    sz: SomeSize,  #373 (line in Coconut source)
    get: _coconut.typing.Callable[[T.Any], _coconut_typevar_E_1],  #374 (line in Coconut source)
    ix: T.Any) -> _coconut_typevar_E_1:  #375 (line in Coconut source)
    """
    handleBorderIndex :: Index ix => Border e -> Sz ix -> (ix -> e) -> ix -> e
    -- what's at an index, which can be outside of the array
    """  #380 (line in Coconut source)
    if isSafeIndex(sz, ix):  #382 (line in Coconut source)
        return _coconut_tail_call_of(get)(ix)  #382 (line in Coconut source)
    if (_coconut.isinstance)(border, Fill):  #383 (line in Coconut source)
        return border.x  #383 (line in Coconut source)
    return _coconut_tail_call_of(get)(fromDims(tuple(_coconut.map(_coconut_partial(_repaired, border), toDims(ix), tuple(toSz(sz))))))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleBorderIndex)  #371 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    def _repaired(border: Border[T.Any], i: int, n: int) -> int:  #388 (line in Coconut source)

        if 0 <= i < n:  #390 (line in Coconut source)
            return i  #390 (line in Coconut source)
        if _coconut.isinstance(border, Edge):  #391 (line in Coconut source)
            return 0 if i < 0 else n - 1  #391 (line in Coconut source)
        if _coconut.isinstance(border, Reflect):  #392 (line in Coconut source)
            return (-i - 1) % n  #392 (line in Coconut source)
        if _coconut.isinstance(border, Continue):  #393 (line in Coconut source)
            return (-i if i < 0 else -i - 2) % n  #393 (line in Coconut source)
        return i % n  #394 (line in Coconut source)


else:  #388 (line in Coconut source)
    @_coconut_match_params('1 border, i, n', {"border": 'Border[T.Any]', "i": 'int', "n": 'int', "return": 'int'})  #388 (line in Coconut source)
    def _repaired(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
        if not _coconut_match_check_1:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #390 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #390 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7  #390 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_1 = True  #390 (line in Coconut source)
            if _coconut_match_check_1:  #390 (line in Coconut source)
                i = _coconut_match_set_name_i  #390 (line in Coconut source)
                n = _coconut_match_set_name_n  #390 (line in Coconut source)
                if 0 <= i < n:  #390 (line in Coconut source)

                    return i  #390 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_1 = False  #390 (line in Coconut source)

        if not _coconut_match_check_1:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #391 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #391 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Edge):  #391 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Edge and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Edge, 'Edge', 0)  #391 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_10  #391 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_11  #391 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)
                i = _coconut_match_set_name_i  #391 (line in Coconut source)
                n = _coconut_match_set_name_n  #391 (line in Coconut source)

                return 0 if i < 0 else n - 1  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #392 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #392 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #392 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Reflect):  #392 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Reflect and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, Reflect, 'Reflect', 0)  #392 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_14  #392 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_15  #392 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                i = _coconut_match_set_name_i  #392 (line in Coconut source)
                n = _coconut_match_set_name_n  #392 (line in Coconut source)

                return (-i - 1) % n  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #393 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Continue):  #393 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Continue and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, Continue, 'Continue', 0)  #393 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_18  #393 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_19  #393 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                i = _coconut_match_set_name_i  #393 (line in Coconut source)
                n = _coconut_match_set_name_n  #393 (line in Coconut source)

                return (-i if i < 0 else -i - 2) % n  #393 (line in Coconut source)

        if not _coconut_match_check_1:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #394 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #394 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_21  #394 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_22  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_1 = True  #394 (line in Coconut source)
            if _coconut_match_check_1:  #394 (line in Coconut source)
                i = _coconut_match_set_name_i  #394 (line in Coconut source)
                n = _coconut_match_set_name_n  #394 (line in Coconut source)

                return i % n  #394 (line in Coconut source)



        if _coconut_match_check_1 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _repaired', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




if TYPE_CHECKING:  #397 (line in Coconut source)
    Stride = _coconut.TypeAliasType("Stride", '_coconut.typing.Union[int, Dims]')  # type: _coconut.typing.TypeAlias  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    Stride = _coconut_type_alias('Stride', '_coconut.typing.Union[int, Dims]', _coconut.globals())  #397 (line in Coconut source)



@_coconut_tco  #400 (line in Coconut source)
def strideSize(stride: Stride, sz: SomeSize) -> Sz:  #400 (line in Coconut source)
    """
    strideSize :: Index ix => Stride ix -> Sz ix -> Sz ix
    -- how large an array is of which only one in so many elements is taken
    """  #404 (line in Coconut source)
    _coconut_where_dims_5 = tuple(toSz(sz))  #406 (line in Coconut source)


    return _coconut_tail_call_of(Sz)(*((n - 1) // k + 1 for n, k in zip(_coconut_where_dims_5, strides(stride, len(_coconut_where_dims_5)))))  #405 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(strideSize)  #400 (line in Coconut source)


def strides(stride: Stride, n: int) -> Dims:  #409 (line in Coconut source)
    """A stride along each dimension: the same for all of them if it's an int."""  #410 (line in Coconut source)
    return (stride,) * n if (_coconut.isinstance)(stride, int) else stride  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strides)  #409 (line in Coconut source)


__all__ = [  #414 (line in Coconut source)
    "Border",  #415 (line in Coconut source)
    "consSz",  #416 (line in Coconut source)
    "Continue",  #417 (line in Coconut source)
    "Dim",  #418 (line in Coconut source)
    "Dims",  #419 (line in Coconut source)
    "DimTooLongException",  #420 (line in Coconut source)
    "DimTooShortException",  #421 (line in Coconut source)
    "dropDim_",  #422 (line in Coconut source)
    "dropDimM",  #423 (line in Coconut source)
    "Edge",  #424 (line in Coconut source)
    "Fill",  #425 (line in Coconut source)
    "fromDims",  #426 (line in Coconut source)
    "fromLinearIndex",  #427 (line in Coconut source)
    "getDim_",  #428 (line in Coconut source)
    "getDimM",  #429 (line in Coconut source)
    "handleBorderIndex",  #430 (line in Coconut source)
    "headDim",  #431 (line in Coconut source)
    "IndexDimensionException",  #432 (line in Coconut source)
    "IndexException",  #433 (line in Coconut source)
    "IndexOutOfBoundsException",  #434 (line in Coconut source)
    "IndexZeroException",  #435 (line in Coconut source)
    "indices",  #436 (line in Coconut source)
    "initDim",  #437 (line in Coconut source)
    "insertDim_",  #438 (line in Coconut source)
    "insertDimM",  #439 (line in Coconut source)
    "insertSz_",  #440 (line in Coconut source)
    "insertSzM",  #441 (line in Coconut source)
    "isNotZeroSz",  #442 (line in Coconut source)
    "isSafeIndex",  #443 (line in Coconut source)
    "isZeroSz",  #444 (line in Coconut source)
    "Ix",  #445 (line in Coconut source)
    "Ix0",  #446 (line in Coconut source)
    "Ix1",  #447 (line in Coconut source)
    "Ix2",  #448 (line in Coconut source)
    "Ix3",  #449 (line in Coconut source)
    "Ix4",  #450 (line in Coconut source)
    "Ix5",  #451 (line in Coconut source)
    "lastDim",  #452 (line in Coconut source)
    "liftIndex",  #453 (line in Coconut source)
    "liftIndex2",  #454 (line in Coconut source)
    "liftSz",  #455 (line in Coconut source)
    "liftSz2",  #456 (line in Coconut source)
    "MassivException",  #457 (line in Coconut source)
    "modifyDim_",  #458 (line in Coconut source)
    "modifyDimM",  #459 (line in Coconut source)
    "oneIndex",  #460 (line in Coconut source)
    "oneSz",  #461 (line in Coconut source)
    "pullOutDim_",  #462 (line in Coconut source)
    "pullOutDimM",  #463 (line in Coconut source)
    "pullOutSz_",  #464 (line in Coconut source)
    "pullOutSzM",  #465 (line in Coconut source)
    "Reflect",  #466 (line in Coconut source)
    "setDim_",  #467 (line in Coconut source)
    "setDimM",  #468 (line in Coconut source)
    "setSz_",  #469 (line in Coconut source)
    "setSzM",  #470 (line in Coconut source)
    "ShapeException",  #471 (line in Coconut source)
    "SizeElementsMismatchException",  #472 (line in Coconut source)
    "SizeEmptyException",  #473 (line in Coconut source)
    "SizeException",  #474 (line in Coconut source)
    "SizeMismatchException",  #475 (line in Coconut source)
    "SizeSubregionException",  #476 (line in Coconut source)
    "snocSz",  #477 (line in Coconut source)
    "SomeSize",  #478 (line in Coconut source)
    "Stride",  #479 (line in Coconut source)
    "strides",  #480 (line in Coconut source)
    "strideSize",  #481 (line in Coconut source)
    "Sz",  #482 (line in Coconut source)
    "Sz1",  #483 (line in Coconut source)
    "Sz2",  #484 (line in Coconut source)
    "Sz3",  #485 (line in Coconut source)
    "tailDim",  #486 (line in Coconut source)
    "throwing",  #487 (line in Coconut source)
    "toDims",  #488 (line in Coconut source)
    "toLinearIndex",  #489 (line in Coconut source)
    "toSz",  #490 (line in Coconut source)
    "unconsSz",  #491 (line in Coconut source)
    "unsnocSz",  #492 (line in Coconut source)
    "Wrap",  #493 (line in Coconut source)
    "zeroIndex",  #494 (line in Coconut source)
    "zeroSz"]  #495 (line in Coconut source)
