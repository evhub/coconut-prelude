#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f27494d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Array/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array: arrays of any number of dimensions (the massiv package).

Like in Haskell, import it qualified, since many functions have names of the Prelude's:

    import prelude.Data.Massiv.Array as A
    from prelude.Data.Massiv.Array import operator !>, operator !><!

    table = A.makeArray(A.Par, (9, 9), def ((i, j)) => (i + 1) * (j + 1))    # a delayed array
    (table !> 2)[3]                         # 12: an element of a row
    A.sum(A.map((. ** 2), table))           # 81225, without any array in between
    square = A.computeAs(A.P, table)        # all elements, calculated by several threads
    square !><! square                      # matrix multiplication

An index is an int, or a tuple of them. An array's representation is a value: A.P, U, S, or B
have all of their elements; A.D is a function of an index, DL and DS what makes elements one
after another (DS of any number), and DW one with a fast way for what's not near the border. What
gives an array in any representation takes a representation first if its name ends in As or R.

The others only calculate elements when they're needed, each time, so use computeAs (or
compute) before going through an array more than once.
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

import prelude.Data.Massiv.Array.Manifest as _Manifest  #26 (line in Coconut source)
import prelude.Data.Massiv.Array.Mutable as _Mutable  #27 (line in Coconut source)
import prelude.Data.Massiv.Array.Numeric as _Numeric  #28 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Construct as _Construct  #29 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Fold as _Fold  #30 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Map as _Map  #31 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Slice as _Slice  #32 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Sort as _Sort  #33 (line in Coconut source)
import prelude.Data.Massiv.Array.Ops.Transform as _Transform  #34 (line in Coconut source)
import prelude.Data.Massiv.Array.Stencil as _Stencil  #35 (line in Coconut source)
import prelude.Data.Massiv.Core as _Core  #36 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Manifest")  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Data.Massiv.Array.Manifest import *  # NOQA (re-exported)  #37 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #37 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Mutable")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Mutable import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Numeric")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U2b_U21  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2b_U2e  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2b  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2b_U2e  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U2d_U21  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2d_U2e  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2d  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2d_U2e  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U2a_U21  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2a_U2e  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2a  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2a_U2e  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U2f_U21  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2f_U2e  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2f  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2f_U2e  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U5e  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U5e_U5e  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U2a_U2a  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U2e_U21  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U3e_U3c  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U3e_U3c  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U3e_U3c_U2e  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U3e_U3c_U21  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U2e_U3e_U3c_U2e  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric import _coconut_op_U21_U3e_U3c_U21  # NOQA (re-exported)  #46 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Construct")  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import *  # NOQA (re-exported)  #47 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #47 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Fold")  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Fold import *  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Map")  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Map import *  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Slice")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U21_U3e  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U3c_U21  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U3c_U21_U3e  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U21_U3f_U3e  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U3c_U21_U3f  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import _coconut_op_U3c_U21_U3f_U3e  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Sort")  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Sort import *  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Ops.Transform")  # NOQA (re-exported)  #54 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Transform import *  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Array.Stencil")  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Data.Massiv.Array.Stencil import *  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Core")  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Data.Massiv.Core import *  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (re-exported)  #56 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def iterateUntil(  #59 (line in Coconut source)
    done: _coconut.typing.Callable[[int, Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0], Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0]], bool],  #60 (line in Coconut source)
    step: _coconut.typing.Callable[[int, Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0]], Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0]],  #61 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0]  #62 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_0, _coconut_typevar_E_0]:  #63 (line in Coconut source)
    """
    iterateUntil :: (Load r' ix e, Manifest r e, NFData (Array r ix e)) => (Int -> Array r ix e -> Array r ix e -> Bool) -> (Int -> Array r ix e -> Array r' ix e) -> Array r ix e -> Array r ix e
    -- goes on until a condition holds for the number of the step, the array before, and the new one
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_iterated)(0, done, step, arr)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntil)  #59 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _iterated(n: int, done: T.Any, step: T.Any, arr: T.Any) -> T.Any:  #71 (line in Coconut source)
    while True:  #71 (line in Coconut source)
        _coconut_where_new_0 = likeIt(arr, step(n, arr))  #73 (line in Coconut source)


        if done(n, arr, _coconut_where_new_0):  #72 (line in Coconut source)
            return _coconut_where_new_0  #72 (line in Coconut source)
        try:  #72 (line in Coconut source)
            _coconut_tre_check_0 = _iterated is _coconut_recursive_func_0  #72 (line in Coconut source)
        except _coconut.NameError:  #72 (line in Coconut source)
            _coconut_tre_check_0 = False  #72 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #72 (line in Coconut source)
            (n, done, step, arr,) = (n + 1, done, step, _coconut_where_new_0,)  #72 (line in Coconut source)
            continue  #72 (line in Coconut source)
        else:  #72 (line in Coconut source)
            return _coconut_tail_call_of(_iterated)(n + 1, done, step, _coconut_where_new_0)  #72 (line in Coconut source)
        return None  #71 (line in Coconut source)

_coconut_recursive_func_0 = _iterated  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterated)  #71 (line in Coconut source)


__all__ = [  #76 (line in Coconut source)
    "iterateUntil",]  #77 (line in Coconut source)

__all__.extend(_Manifest.__all__)  # NOQA (re-exported; pyright reads this form)  #80 (line in Coconut source)
__all__.extend(_Mutable.__all__)  # NOQA (re-exported; pyright reads this form)  #81 (line in Coconut source)
__all__.extend(_Numeric.__all__)  # NOQA (re-exported; pyright reads this form)  #82 (line in Coconut source)
__all__.extend(_Construct.__all__)  # NOQA (re-exported; pyright reads this form)  #83 (line in Coconut source)
__all__.extend(_Fold.__all__)  # NOQA (re-exported; pyright reads this form)  #84 (line in Coconut source)
__all__.extend(_Map.__all__)  # NOQA (re-exported; pyright reads this form)  #85 (line in Coconut source)
__all__.extend(_Slice.__all__)  # NOQA (re-exported; pyright reads this form)  #86 (line in Coconut source)
__all__.extend(_Sort.__all__)  # NOQA (re-exported; pyright reads this form)  #87 (line in Coconut source)
__all__.extend(_Transform.__all__)  # NOQA (re-exported; pyright reads this form)  #88 (line in Coconut source)
__all__.extend(_Stencil.__all__)  # NOQA (re-exported; pyright reads this form)  #89 (line in Coconut source)
__all__.extend(_Core.__all__)  # NOQA (re-exported; pyright reads this form)  #90 (line in Coconut source)
