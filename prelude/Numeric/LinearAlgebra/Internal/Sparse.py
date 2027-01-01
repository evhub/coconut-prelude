#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4fe67738

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Sparse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
hmatrix's sparse matrices, and the conjugate gradient method.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from math import sqrt as _sqrt  #6 (line in Coconut source)

from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import norm_2  #9 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import assoc  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cols  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import konst  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Matrix  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import mXv  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import rows  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import tr  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import udot  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Vector  #10 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    AssocMatrix = _coconut.TypeAliasType("AssocMatrix", '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), float])]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    AssocMatrix = _coconut_type_alias('AssocMatrix', '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), float])]', _coconut.globals())  #22 (line in Coconut source)



class _coconut_union_GMatrix(_coconut.union_base):  #25 (line in Coconut source)
    """
    data GMatrix
    -- a matrix that can be sparse, which g @ v multiplies a vector by: each row's elements, with
    --  the columns they're in; or a diagonal; or any matrix
    """  #30 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SparseR], _coconut.typing.Type[Diag], _coconut.typing.Type[Dense]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GMatrix]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('SparseR', 'Diag', 'Dense')  #25 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def __matmul__(self: GMatrix, v: Vector[float]) -> Vector[float]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
        return _coconut_tail_call_of(gmXv)(self, v)  #35 (line in Coconut source)


    if TYPE_CHECKING:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        def __transpose__(self: GMatrix) -> GMatrix:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
                if _coconut.isinstance(self, SparseR) or _coconut.isinstance(self, Diag) or _coconut.isinstance(self, Dense):  #37 (line in Coconut source)
                    pass  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #37 (line in Coconut source)
            if _coconut.isinstance(self, SparseR):  #39 (line in Coconut source)
                lines = self.lines  #39 (line in Coconut source)
                _coconut_case_n_0 = self.nRows  #39 (line in Coconut source)
                _coconut_case_m_0 = self.nCols  #39 (line in Coconut source)
                return _sparse(  #39 (line in Coconut source)
                    [((j, i), x) for i, line in enumerate(lines) for j, x in line], _coconut_case_m_0, _coconut_case_n_0)  #40 (line in Coconut source)
            if _coconut.isinstance(self, Diag):  #42 (line in Coconut source)
                v = self.diagVals  #42 (line in Coconut source)
                _coconut_case_n_1 = self.nRows  #42 (line in Coconut source)
                _coconut_case_m_1 = self.nCols  #42 (line in Coconut source)
                return Diag(v, _coconut_case_m_1, _coconut_case_n_1)  #42 (line in Coconut source)
            if _coconut.isinstance(self, Dense):  #43 (line in Coconut source)
                d = self.gmDense  #43 (line in Coconut source)
                _coconut_case_n_2 = self.nRows  #43 (line in Coconut source)
                _coconut_case_m_2 = self.nCols  #43 (line in Coconut source)
                return Dense(tr(d), _coconut_case_m_2, _coconut_case_n_2)  #43 (line in Coconut source)


            raise _coconut.NotImplementedError  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'GMatrix'}, classdict=_coconut.locals())  #37 (line in Coconut source)
        def __transpose__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #37 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #37 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SparseR):  #39 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SparseR and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, SparseR, 'SparseR', 3)  #39 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_lines = _coconut_match_temp_1[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_1[1]  #39 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_1[2]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    lines = _coconut_match_set_name_lines  #39 (line in Coconut source)
                    n = _coconut_match_set_name_n  #39 (line in Coconut source)
                    m = _coconut_match_set_name_m  #39 (line in Coconut source)

                    return _coconut_tail_call_of(_sparse)(  #39 (line in Coconut source)
                        [((j, i), x) for i, line in enumerate(lines) for j, x in line], m, n)  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Diag):  #42 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Diag and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, Diag, 'Diag', 3)  #42 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_3[0]  #42 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[1]  #42 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_3[2]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    v = _coconut_match_set_name_v  #42 (line in Coconut source)
                    n = _coconut_match_set_name_n  #42 (line in Coconut source)
                    m = _coconut_match_set_name_m  #42 (line in Coconut source)

                    return Diag(v, m, n)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Dense):  #43 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Dense and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, Dense, 'Dense', 3)  #43 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_5[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_5[1]  #43 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_5[2]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    d = _coconut_match_set_name_d  #43 (line in Coconut source)
                    n = _coconut_match_set_name_n  #43 (line in Coconut source)
                    m = _coconut_match_set_name_m  #43 (line in Coconut source)

                    return Dense(tr(d), m, n)  #43 (line in Coconut source)



            if _coconut_match_check_0 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transpose__', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GMatrix = _coconut.class_named(_coconut_py_str('GMatrix'))(_coconut_union_GMatrix)  #25 (line in Coconut source)
class SparseR(_coconut_union_GMatrix, _coconut.NamedTuple("SparseR", [("lines", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[int, float])]]'), ("nRows", 'int'), ("nCols", 'int')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('lines', 'nRows', 'nCols')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        lines: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[int, float])]]  #31 (line in Coconut source)
        nRows: int  #31 (line in Coconut source)
        nCols: int  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines, nRows, nCols,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines', 'nRows', 'nCols'))  #31 (line in Coconut source)
class Diag(_coconut_union_GMatrix, _coconut.NamedTuple("Diag", [("diagVals", 'Vector[float]'), ("nRows", 'int'), ("nCols", 'int')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('diagVals', 'nRows', 'nCols')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        diagVals: Vector[float]  #32 (line in Coconut source)
        nRows: int  #32 (line in Coconut source)
        nCols: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diagVals, nRows, nCols,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diagVals', 'nRows', 'nCols'))  #32 (line in Coconut source)
class Dense(_coconut_union_GMatrix, _coconut.NamedTuple("Dense", [("gmDense", 'Matrix[float]'), ("nRows", 'int'), ("nCols", 'int')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('gmDense', 'nRows', 'nCols')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        gmDense: Matrix[float]  #33 (line in Coconut source)
        nRows: int  #33 (line in Coconut source)
        nCols: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gmDense, nRows, nCols,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gmDense', 'nRows', 'nCols'))  #33 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    GMatrix: _coconut.typing.TypeAlias = SparseR | Diag | Dense  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_GMatrix.__union_variants__ = (SparseR, Diag, Dense)  #25 (line in Coconut source)
    _coconut_union_GMatrix.__union__ = _coconut_union_GMatrix  #25 (line in Coconut source)
    GMatrix = _coconut_union_GMatrix  #25 (line in Coconut source)

def _sparse(found: AssocMatrix, r: int, c: int) -> GMatrix:  #46 (line in Coconut source)
    """A sparse matrix, from its elements."""  #47 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((ij[1], x)) for [ij, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #48 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_set_name_ij = _coconut.unmatched  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #48 (line in Coconut source)
                ij = _coconut.unmatched  #48 (line in Coconut source)
                x = _coconut.unmatched  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ij, x))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #48 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ij, x))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            _coconut_match_set_name_ij = _coconut_match_temp_6[0]  #48 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[1]  #48 (line in Coconut source)
            if _coconut_match_kwargs:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ij, x))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            ij = _coconut_match_set_name_ij  #48 (line in Coconut source)
            x = _coconut_match_set_name_x  #48 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #48 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ij, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
            return (ij[1], x)  #48 (line in Coconut source)

    lines = collectby(((lambda _coconut_obj: _coconut_obj[0][0]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (0)))), found, (((lambda _coconut_lambda_arg_0: ([((ij[1], x)) for [ij, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #48 (line in Coconut source)
    return SparseR(tuple((tuple(sorted(lines.get(i, ()))) for i in range(r))), r, c)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sparse)  #46 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def mkSparse(found: AssocMatrix) -> GMatrix:  #52 (line in Coconut source)
    """
    mkSparse :: AssocMatrix -> GMatrix
    -- a matrix from its elements, [((row, column), element), ...], where the others are 0
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_sparse)(found, *_sizes_of(found))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSparse)  #52 (line in Coconut source)


def _sizes_of(found: AssocMatrix) -> (_coconut.typing.Tuple[int, int]):  #60 (line in Coconut source)
    """The sizes of a matrix, from the last of its elements."""  #61 (line in Coconut source)
    return (  #62 (line in Coconut source)
        max((i for (i, _), _ in found), default=-1) + 1,  #63 (line in Coconut source)
        max((j for (_, j), _ in found), default=-1) + 1)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sizes_of)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def toDense(found: AssocMatrix) -> Matrix[float]:  #68 (line in Coconut source)
    """
    toDense :: AssocMatrix -> Matrix Double
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(assoc)(_sizes_of(found), 0.0, found)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDense)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def mkDiagR(r: int, c: int, v: Vector[float]) -> GMatrix:  #75 (line in Coconut source)
    """
    mkDiagR :: Int -> Int -> Vector Double -> GMatrix
    -- a matrix with r rows and c columns, with v on its diagonal
    """  #79 (line in Coconut source)
    if len(v) <= min(r, c):  #82 (line in Coconut source)
        return Diag(v, r, c)  #81 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"mkDiagR: incorrect sizes ({r},{c}) [{len(v)}]")  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDiagR)  #75 (line in Coconut source)


def mkDense(m: Matrix[float]) -> GMatrix:  #87 (line in Coconut source)
    """
    mkDense :: Matrix Double -> GMatrix
    """  #90 (line in Coconut source)
    return Dense(m, rows(m), cols(m))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDense)  #87 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def gmXv(g: GMatrix, v: Vector[float]) -> Vector[float]:  #94 (line in Coconut source)
        """
    (!#>) :: GMatrix -> Vector Double -> Vector Double
    -- a matrix by a vector, which is g @ v
    """  #94 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #94 (line in Coconut source)
            if _coconut.isinstance(g, SparseR) or _coconut.isinstance(g, Diag) or _coconut.isinstance(g, Dense):  #94 (line in Coconut source)
                pass  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                _coconut.match_must_be_total(g)  #94 (line in Coconut source)
        if len(v) != g.nCols:  #100 (line in Coconut source)
            return error(  #100 (line in Coconut source)
                f"gmXv: incorrect sizes: ({g.nRows},{g.nCols}) x {len(v)}")  #101 (line in Coconut source)
        if _coconut.isinstance(g, SparseR):  #103 (line in Coconut source)
            lines = g.lines  #103 (line in Coconut source)
            return Vector(  #103 (line in Coconut source)
                (sum((x * v[j] for j, x in line), 0.0) for line in lines))  #104 (line in Coconut source)
        if _coconut.isinstance(g, Diag):  #106 (line in Coconut source)
            d = g.diagVals  #106 (line in Coconut source)
            n = g.nRows  #106 (line in Coconut source)
            return Vector(  #106 (line in Coconut source)
                (d[i] * v[i] if i < len(d) else 0.0 for i in range(n)))  #107 (line in Coconut source)
        if _coconut.isinstance(g, Dense):  #109 (line in Coconut source)
            m = g.gmDense  #109 (line in Coconut source)
            return mXv(m, v)  #109 (line in Coconut source)


        # Conjugate gradients:


        raise _coconut.NotImplementedError  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 g, v', {"g": 'GMatrix', "v": 'Vector[float]', "return": 'Vector[float]'})  #94 (line in Coconut source)
    def gmXv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    (!#>) :: GMatrix -> Vector Double -> Vector Double
    -- a matrix by a vector, which is g @ v
    """  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #100 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_7  #100 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_8  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                g = _coconut_match_set_name_g  #100 (line in Coconut source)
                v = _coconut_match_set_name_v  #100 (line in Coconut source)
                if len(v) != g.nCols:  #100 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #100 (line in Coconut source)
                        f"gmXv: incorrect sizes: ({g.nRows},{g.nCols}) x {len(v)}")  #101 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_1 = False  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SparseR):  #103 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SparseR and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, SparseR, 'SparseR', 3)  #103 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #103 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_11[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #103 (line in Coconut source)
                v = _coconut_match_set_name_v  #103 (line in Coconut source)

                return _coconut_tail_call_of(Vector)(  #103 (line in Coconut source)
                    (sum((x * v[j] for j, x in line), 0.0) for line in lines))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Diag):  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Diag and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, Diag, 'Diag', 3)  #106 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_13  #106 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_14[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_14[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                d = _coconut_match_set_name_d  #106 (line in Coconut source)
                n = _coconut_match_set_name_n  #106 (line in Coconut source)
                v = _coconut_match_set_name_v  #106 (line in Coconut source)

                return _coconut_tail_call_of(Vector)(  #106 (line in Coconut source)
                    (d[i] * v[i] if i < len(d) else 0.0 for i in range(n)))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Dense):  #109 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Dense and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, Dense, 'Dense', 3)  #109 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16  #109 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_17[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                m = _coconut_match_set_name_m  #109 (line in Coconut source)
                v = _coconut_match_set_name_v  #109 (line in Coconut source)

                return _coconut_tail_call_of(mXv)(m, v)  #109 (line in Coconut source)






        if _coconut_match_check_1 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gmXv', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




class CGState(_coconut.NamedTuple("CGState", [("cgp", 'Vector[float]'), ("cgr", 'Vector[float]'), ("cgr2", 'float'), ("cgx", 'Vector[float]'), ("cgdx", 'float')])):  #115 (line in Coconut source)
    """
    data CGState
    -- one step of cgSolve_: the direction, the residual and the square of its length, the
    --  solution so far, and how much of a step that was
    """  #126 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('cgp', 'cgr', 'cgr2', 'cgx', 'cgdx')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        cgp: Vector[float]  #115 (line in Coconut source)
        cgr: Vector[float]  #115 (line in Coconut source)
        cgr2: float  #115 (line in Coconut source)
        cgx: Vector[float]  #115 (line in Coconut source)
        cgdx: float  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cgp, cgr, cgr2, cgx, cgdx,) = _coconut.data_field_getters(5)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cgp', 'cgr', 'cgr2', 'cgx', 'cgdx'))  #115 (line in Coconut source)

def _step(  #129 (line in Coconut source)
    symmetric: bool,  #130 (line in Coconut source)
    turned: _coconut.typing.Callable[[Vector[float]], Vector[float]],  #131 (line in Coconut source)
    by: _coconut.typing.Callable[[Vector[float]], Vector[float]],  #132 (line in Coconut source)
    state: CGState  #133 (line in Coconut source)
    ) -> CGState:  #134 (line in Coconut source)
    """One step of the conjugate gradient method, or of the one for A* A."""  #135 (line in Coconut source)
    p, r, r2, x, _ = state  #136 (line in Coconut source)
    found = by(p)  #137 (line in Coconut source)
    alpha = r2 / (udot(p, found) if symmetric else norm_2(found)**2)  #138 (line in Coconut source)
    dx = p * alpha  #139 (line in Coconut source)
    r1 = r - (found if symmetric else turned(found)) * alpha  #140 (line in Coconut source)
    r12 = udot(r1, r1)  #141 (line in Coconut source)
    return CGState(  #142 (line in Coconut source)
        r1 + p * (r12 / r2), r1, r12, x + dx, norm_2(dx) / max(1.0, norm_2(x)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #129 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def cgSolve_(  #147 (line in Coconut source)
    symmetric: bool,  #148 (line in Coconut source)
    eb: float,  #149 (line in Coconut source)
    ex: float,  #150 (line in Coconut source)
    n: int,  #151 (line in Coconut source)
    a: GMatrix,  #152 (line in Coconut source)
    b: Vector[float],  #153 (line in Coconut source)
    x0: _coconut.typing.Optional[Vector[float]]  #154 (line in Coconut source)
    ) -> T.List[CGState]:  #155 (line in Coconut source)
    """
    cgSolve' :: Bool -> R -> R -> Int -> GMatrix -> Vector R -> Vector R -> [CGState]
    -- cgSolve's steps, at most n of them, from x0 (or from zeros, for None), until the residual is
    --  less than eb of b, or a step changes less than ex of the solution
    """  #160 (line in Coconut source)
    by = _coconut_partial(gmXv, a)  #161 (line in Coconut source)
    turned = _coconut_partial(gmXv, tr(a))  #162 (line in Coconut source)
    target = b if symmetric else turned(b)  #163 (line in Coconut source)
    start = (konst(0.0, len(target)) if x0 is None else x0)  #164 (line in Coconut source)
    r0 = target - (by(start) if symmetric else turned(by(start)))  #165 (line in Coconut source)

    def enough(state: CGState) -> bool:  #167 (line in Coconut source)
        return (state.cgr2 < udot(target, target) * eb**2 or state.cgdx < ex)  #168 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(enough, None, lambda: {"CGState": lambda: CGState, "bool": lambda: bool})  #167 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def _coconut_where_go_0(states: T.List[CGState]) -> T.List[CGState]:  #171 (line in Coconut source)
        while True:  #172 (line in Coconut source)
            if len(states) >= n or enough(states[-1]) or not states[-1].cgr2:  #174 (line in Coconut source)
                return states  #174 (line in Coconut source)
            try:  #175 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_where_go_0 is _coconut_recursive_func_0  #175 (line in Coconut source)
            except _coconut.NameError:  #175 (line in Coconut source)
                _coconut_tre_check_0 = False  #175 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #175 (line in Coconut source)
                (states,) = ([*states, _step(symmetric, turned, by, states[-1])],)  #175 (line in Coconut source)
                continue  #175 (line in Coconut source)
            else:  #175 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_go_0)([*states, _step(symmetric, turned, by, states[-1])])  #175 (line in Coconut source)
            return None  #172 (line in Coconut source)


    _coconut_recursive_func_0 = _coconut_where_go_0  #172 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T, "CGState": lambda: CGState})  #172 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)([CGState(r0, r0, udot(r0, r0), start, 1.0),])  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cgSolve_)  #147 (line in Coconut source)


def cgSolve(symmetric: bool, a: GMatrix, b: Vector[float]) -> Vector[float]:  #179 (line in Coconut source)
    """
    cgSolve :: Bool -> GMatrix -> Vector R -> Vector R
    -- solves a linear system by the conjugate gradient method, where the matrix is positive
    --  definite if it's said to be symmetric; otherwise it can be any, and this is the least
    --  squares solution
    """  #185 (line in Coconut source)
    return cgSolve_(symmetric, 1e-4, 1e-3, max(10, round(_sqrt(len(b)))), a, b, None)[-1].cgx  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cgSolve)  #179 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "AssocMatrix",  #190 (line in Coconut source)
    "cgSolve",  #191 (line in Coconut source)
    "cgSolve_",  #192 (line in Coconut source)
    "CGState",  #193 (line in Coconut source)
    "Dense",  #194 (line in Coconut source)
    "Diag",  #195 (line in Coconut source)
    "GMatrix",  #196 (line in Coconut source)
    "gmXv",  #197 (line in Coconut source)
    "mkDense",  #198 (line in Coconut source)
    "mkDiagR",  #199 (line in Coconut source)
    "mkSparse",  #200 (line in Coconut source)
    "SparseR",  #201 (line in Coconut source)
    "toDense"]  #202 (line in Coconut source)
