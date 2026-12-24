#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6131dac1

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Sequence/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequence.NonEmpty (from the nonempty-containers package): sequences that
have something in them.

An NESeq is a Seq that can't be empty, so NESeq(1, 2) also works with the
functions of Data.Sequence. The functions here differ from those in that they
result in NESeqs where the result can't be empty either, and in Theses of them
where only one of two parts can be. Haskell's x :<|| s and s :||> x are
cons(x, s) and snoc(s, x).

    s = fromList([3, 1, 2])
    head(sort(s)) == 1
    partition((.>1), s) == These(NESeq(3, 2), NESeq(1))
    insertSeqAt(0, "x", Seq()) == NESeq("x")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

import prelude.Data.Sequence as _Seq  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.foldable import toList as _toList  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Ordering  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #23 (line in Coconut source)
from prelude.Data.Sequence import Seq  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import length  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import lookup  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import index  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import filter_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import takeWhileL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import takeWhileR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import dropWhileL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import dropWhileR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import take  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import drop  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import deleteAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import elemIndexL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import elemIndexR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import elemIndicesL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import elemIndicesR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import findIndexL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import findIndexR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import findIndicesL  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import findIndicesR  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import foldMapWithIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import foldlWithIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.Sequence import foldrWithIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Data.These import That  #49 (line in Coconut source)
from prelude.Data.These import These  #49 (line in Coconut source)
from prelude.Data.These import These_  #49 (line in Coconut source)
from prelude.Data.These import This  #49 (line in Coconut source)

A = T.TypeVar("A")  #51 (line in Coconut source)
B = T.TypeVar("B")  #52 (line in Coconut source)
C = T.TypeVar("C")  #53 (line in Coconut source)

# (of a NonEmpty or a list, which are too alike for pyright to tell apart)
_elements: _coconut.typing.Callable[[T.Any], T.Any] = _toList  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #74 (line in Coconut source)
class NESeq(Seq[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    """
    data NESeq a = a :<|| Seq a
    -- NESeq(*xs) throws an error if there are none; see nonEmptySeq
    """  #63 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __new__(cls, *items: _coconut_typevar_A_0) -> T.Self:  #65 (line in Coconut source)
        s = super().__new__(cls, *items)  #66 (line in Coconut source)
        if items:  #67 (line in Coconut source)
            return s  #67 (line in Coconut source)
        return _coconut_tail_call_of(error)("NESeq: empty sequence")  #67 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NESeq[_coconut_typevar_B_0]:  #69 (line in Coconut source)
        return NESeq(*_builtin_map(func, self))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __pure__(x: T.Any) -> NESeq[T.Any]:  #72 (line in Coconut source)
        return NESeq(x)  #72 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Seq[_coconut_typevar_B_1]]) -> NESeq[_coconut_typevar_B_1]:  #74 (line in Coconut source)
        return NESeq(*Seq(*self).__bind__(func))  #74 (line in Coconut source)


    def __mappend__(self, other: Seq[_coconut_typevar_A_0]) -> NESeq[_coconut_typevar_A_0]:  #76 (line in Coconut source)
        return NESeq(*self, *other)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(traverseWithIndex)(lambda _, x: func(x), self)  #78 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

_builtin_map = map  #81 (line in Coconut source)


# From and to sequences:


@_coconut_tco  #87 (line in Coconut source)
def nonEmptySeq(s: Seq[A]) -> Maybe[NESeq[A]]:  #87 (line in Coconut source)
    """
    nonEmptySeq :: Seq a -> Maybe (NESeq a)
    """  #90 (line in Coconut source)
    if s:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NESeq(*s))  #91 (line in Coconut source)
    return nothing  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmptySeq)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def toSeq(s: NESeq[A]) -> Seq[A]:  #94 (line in Coconut source)
    """
    toSeq :: NESeq a -> Seq a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*s)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSeq)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def withNonEmpty(default: B, func: _coconut.typing.Callable[[NESeq[A]], B], s: Seq[A]) -> B:  #101 (line in Coconut source)
    """
    withNonEmpty :: r -> (NESeq a -> r) -> Seq a -> r
    """  #104 (line in Coconut source)
    if s:  #105 (line in Coconut source)
        return _coconut_tail_call_of(func)(NESeq(*s))  #105 (line in Coconut source)
    return default  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonEmpty)  #101 (line in Coconut source)


def unsafeFromSeq(s: Seq[A]) -> NESeq[A]:  #108 (line in Coconut source)
    """
    unsafeFromSeq :: Seq a -> NESeq a
    -- an error if it's empty
    """  #112 (line in Coconut source)
    return NESeq(*s)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromSeq)  #108 (line in Coconut source)


def insertSeqAt(i: int, x: A, s: Seq[A]) -> NESeq[A]:  #116 (line in Coconut source)
    """
    insertSeqAt :: Int -> a -> Seq a -> NESeq a
    """  #119 (line in Coconut source)
    return NESeq(*_Seq.insertAt(i, x, s))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSeqAt)  #116 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _these(parts: (_coconut.typing.Tuple[Seq[_coconut_typevar_A_1], Seq[_coconut_typevar_A_1]])) -> These_[NESeq[_coconut_typevar_A_1], NESeq[_coconut_typevar_A_1]]:  #123 (line in Coconut source)
        """Two parts of a nonempty sequence."""  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #123 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Seq, 'Seq', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Seq, 'Seq', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Seq, _coconut.typing.cast(Seq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_item_0 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #126 (line in Coconut source)
            _coconut_case_s_0 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            return This(NESeq(*_coconut_case_s_0))  #126 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Seq, _coconut.typing.cast(Seq, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_t_0 = _coconut_sentinel  #127 (line in Coconut source)
            _coconut_case_item_1 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #127 (line in Coconut source)
            return That(NESeq(*_coconut_case_t_0))  #127 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #128 (line in Coconut source)
            _coconut_case_s_1 = _coconut_case_t_1 = _coconut_sentinel  #128 (line in Coconut source)
            return These(NESeq(*_coconut_case_s_1), NESeq(*_coconut_case_t_1))  #128 (line in Coconut source)


# Construction:


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 parts')  #124 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """Two parts of a nonempty sequence."""  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #126 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[1]  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Seq):  #126 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Seq, 'Seq', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                s = _coconut_match_set_name_s  #126 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these[A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                return _coconut_tail_call_of(This)(NESeq(*s))  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if not TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 1 else -1  #127 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #127 (line in Coconut source)
                if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #127 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3[1]  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Seq):  #127 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Seq, 'Seq', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #127 (line in Coconut source)
                                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                    _coconut_match_check_0 = True  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    t = _coconut_match_set_name_t  #127 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #127 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these[A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)

                    return _coconut_tail_call_of(That)(NESeq(*t))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #128 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_6[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6[1]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    s = _coconut_match_set_name_s  #128 (line in Coconut source)
                    t = _coconut_match_set_name_t  #128 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these[A]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                    return _coconut_tail_call_of(These)(NESeq(*s), NESeq(*t))  #128 (line in Coconut source)






        if _coconut_match_check_0 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these[A]:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




def singleton(x: A) -> NESeq[A]:  #134 (line in Coconut source)
    """
    singleton :: a -> NESeq a
    """  #137 (line in Coconut source)
    return NESeq(x)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #134 (line in Coconut source)


def cons(x: A, s: Seq[A]) -> NESeq[A]:  #141 (line in Coconut source)
    """
    cons :: a -> NESeq a -> NESeq a
    -- (<|), and (:<||) for a Seq
    """  #145 (line in Coconut source)
    return NESeq(x, *s)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #141 (line in Coconut source)


def snoc(s: Seq[A], x: A) -> NESeq[A]:  #149 (line in Coconut source)
    """
    snoc :: NESeq a -> a -> NESeq a
    -- (|>), and (:||>) for a Seq
    """  #153 (line in Coconut source)
    return NESeq(*s, x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #149 (line in Coconut source)


def append(s: Seq[A], t: Seq[A]) -> NESeq[A]:  #157 (line in Coconut source)
    """
    append :: NESeq a -> NESeq a -> NESeq a
    -- (><), and (|><) and (><|) for when one of them can be empty
    """  #161 (line in Coconut source)
    return NESeq(*s, *t)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #157 (line in Coconut source)


def fromList(xs: _coconut.typing.Union[NonEmpty[A], _coconut.typing.Iterable[A]]) -> NESeq[A]:  #165 (line in Coconut source)
    """
    fromList :: NonEmpty a -> NESeq a
    -- xs can also be a list, if it isn't empty
    """  #169 (line in Coconut source)
    return NESeq(*_elements(xs))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #165 (line in Coconut source)


def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> NESeq[A]:  #173 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> NESeq a
    """  #176 (line in Coconut source)
    return NESeq(*_Seq.fromFunction(n, func))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #173 (line in Coconut source)


def replicate(n: int, x: A) -> NESeq[A]:  #180 (line in Coconut source)
    """
    replicate :: Int -> a -> NESeq a
    """  #183 (line in Coconut source)
    return NESeq(*_Seq.replicate(n, x))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def replicateA(n: int, action: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    replicateA :: Applicative f => Int -> f a -> f (NESeq a)
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(unsafeFromSeq, _Seq.replicateA(n, action))  #191 (line in Coconut source)


#: replicateA1 :: Apply f => Int -> f a -> f (NESeq a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateA)  #187 (line in Coconut source)


replicateA1 = replicateA  #195 (line in Coconut source)

#: replicateM :: Applicative m => Int -> m a -> m (NESeq a)
replicateM = replicateA  #198 (line in Coconut source)


def cycleTaking(n: int, s: NESeq[A]) -> NESeq[A]:  #201 (line in Coconut source)
    """
    cycleTaking :: Int -> NESeq a -> NESeq a
    """  #204 (line in Coconut source)
    return NESeq(*_Seq.cycleTaking(n, s))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleTaking)  #201 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> NESeq[A]:  #208 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> NESeq a
    """  #211 (line in Coconut source)
    return NESeq(*_Seq.iterateN(n, func, x))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #208 (line in Coconut source)


def unfoldr(func: _coconut.typing.Callable[[B], (_coconut.typing.Tuple[A, Maybe[B]])], seed: B) -> NESeq[A]:  #215 (line in Coconut source)
    """
    unfoldr :: (b -> (a, Maybe b)) -> b -> NESeq a
    """  #218 (line in Coconut source)
    return NESeq(*_Seq.unfoldr(_coconut_partial(_unfold_step, func), Just(seed)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def unfoldl(func: _coconut.typing.Callable[[B], (_coconut.typing.Tuple[Maybe[B], A])], seed: B) -> NESeq[A]:  #222 (line in Coconut source)
    """
    unfoldl :: (b -> (Maybe b, a)) -> b -> NESeq a
    """  #225 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            b = _coconut.typing.cast(_coconut.typing.Any, None)  #226 (line in Coconut source)
        else:  #226 (line in Coconut source)
            try: b = _coconut_lambda_locals_0['b'] if 'b' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #226 (line in Coconut source)
            except _coconut.NameError: pass  #226 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #226 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
            _coconut_match_check_1 = False  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #226 (line in Coconut source)
                rest = _coconut_sentinel  #226 (line in Coconut source)
                x = _coconut_sentinel  #226 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #226 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #226 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_7[0]  #226 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[1]  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #226 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reverse(unfoldr(b => func(b) |> (def ((rest, x)) => (x, rest)), seed))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)
            if _coconut_match_check_1 is False:  #226 (line in Coconut source)
                raise _coconut_FunctionMatchError('reverse(unfoldr(b => func(b) |> (def ((rest, x)) => (x, rest)), seed))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
            return (x, rest)  #226 (line in Coconut source)

        return _coconut_lambda_0  #226 (line in Coconut source)
    return _coconut_tail_call_of(reverse)(unfoldr(lambda b: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: b, )))))(func(b)), seed))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldl)  #222 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def _unfold_step(func: _coconut.typing.Callable[[T.Any], T.Any], seed: Maybe[T.Any]) -> Maybe[T.Any]:  #229 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if _coconut.isinstance(seed, Just):  #231 (line in Coconut source)
            b = _coconut.fields_of(Just)(seed)[0]  #231 (line in Coconut source)
            return Just(func(b))  #231 (line in Coconut source)
        return nothing  #232 (line in Coconut source)


# Parts:


else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('2 func, seed', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "seed": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #230 (line in Coconut source)
    def _unfold_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #231 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[0]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                func = _coconut_match_set_name_func  #231 (line in Coconut source)
                b = _coconut_match_set_name_b  #231 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(b))  #231 (line in Coconut source)

        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if _coconut_match_args_len == 2:  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)

                return nothing  #232 (line in Coconut source)






        if _coconut_match_check_2 is False:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfold_step:', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)




def head(s: NESeq[A]) -> A:  #238 (line in Coconut source)
    """
    head :: NESeq a -> a
    """  #241 (line in Coconut source)
    return s[0]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def tail(s: NESeq[A]) -> Seq[A]:  #245 (line in Coconut source)
    """
    tail :: NESeq a -> Seq a
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*s[1:])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #245 (line in Coconut source)


def last(s: NESeq[A]) -> A:  #252 (line in Coconut source)
    """
    last :: NESeq a -> a
    """  #255 (line in Coconut source)
    return s[-1]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def init(s: NESeq[A]) -> Seq[A]:  #259 (line in Coconut source)
    """
    init :: NESeq a -> Seq a
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*s[:-1])  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #259 (line in Coconut source)


def tails(s: NESeq[A]) -> NESeq[NESeq[A]]:  #266 (line in Coconut source)
    """
    tails :: NESeq a -> NESeq (NESeq a)
    -- all but the empty one, as with inits
    """  #270 (line in Coconut source)
    return NESeq(*(NESeq(*s[i:]) for i in range(len(s))))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #266 (line in Coconut source)


def inits(s: NESeq[A]) -> NESeq[NESeq[A]]:  #274 (line in Coconut source)
    """
    inits :: NESeq a -> NESeq (NESeq a)
    """  #277 (line in Coconut source)
    return NESeq(*(NESeq(*s[:i + 1]) for i in range(len(s))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #274 (line in Coconut source)


def chunksOf(n: int, s: NESeq[A]) -> NESeq[NESeq[A]]:  #281 (line in Coconut source)
    """
    chunksOf :: Int -> NESeq a -> NESeq (NESeq a)
    """  #284 (line in Coconut source)
    return NESeq(*_builtin_map(unsafeFromSeq, _Seq.chunksOf(n, s)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #288 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> NESeq a -> These (NESeq a) (NESeq a)
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.spanl(pred, s))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def spanr(pred: _coconut.typing.Callable[[A], bool], s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #295 (line in Coconut source)
    """
    spanr :: (a -> Bool) -> NESeq a -> These (NESeq a) (NESeq a)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.spanr(pred, s))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanr)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #302 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> NESeq a -> These (NESeq a) (NESeq a)
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.breakl(pred, s))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def breakr(pred: _coconut.typing.Callable[[A], bool], s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #309 (line in Coconut source)
    """
    breakr :: (a -> Bool) -> NESeq a -> These (NESeq a) (NESeq a)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.breakr(pred, s))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakr)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[A], bool], s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #316 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NESeq a -> These (NESeq a) (NESeq a)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.partition(pred, s))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def splitAt(n: int, s: NESeq[A]) -> These_[NESeq[A], NESeq[A]]:  #323 (line in Coconut source)
    """
    splitAt :: Int -> NESeq a -> These (NESeq a) (NESeq a)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Seq.splitAt(n, s))  #327 (line in Coconut source)


# Changing sequences:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #323 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: NESeq[A]) -> NESeq[A]:  #333 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> NESeq a -> NESeq a
    """  #336 (line in Coconut source)
    return NESeq(*_Seq.adjust(func, i, s))  #337 (line in Coconut source)


#: adjust' :: (a -> a) -> Int -> NESeq a -> NESeq a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #333 (line in Coconut source)


adjust_ = adjust  #341 (line in Coconut source)


def update(i: int, x: A, s: NESeq[A]) -> NESeq[A]:  #344 (line in Coconut source)
    """
    update :: Int -> a -> NESeq a -> NESeq a
    """  #347 (line in Coconut source)
    return NESeq(*_Seq.update(i, x, s))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def insertAt(i: int, x: A, s: NESeq[A]) -> NESeq[A]:  #351 (line in Coconut source)
    """
    insertAt :: Int -> a -> NESeq a -> NESeq a
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(insertSeqAt)(i, x, s)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #351 (line in Coconut source)


def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: NESeq[A]) -> NESeq[B]:  #358 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> NESeq a -> NESeq b
    """  #361 (line in Coconut source)
    return NESeq(*_Seq.mapWithIndex(func, s))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: NESeq[A]) -> T.Any:  #365 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> NESeq a -> f (NESeq b)
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(unsafeFromSeq, _Seq.traverseWithIndex(func, Seq(*s)))  #369 (line in Coconut source)


#: traverseWithIndex1 :: Apply f => (Int -> a -> f b) -> NESeq a -> f (NESeq b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #365 (line in Coconut source)


traverseWithIndex1 = traverseWithIndex  #373 (line in Coconut source)


def reverse(s: NESeq[A]) -> NESeq[A]:  #376 (line in Coconut source)
    """
    reverse :: NESeq a -> NESeq a
    """  #379 (line in Coconut source)
    return NESeq(*s[::-1])  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #376 (line in Coconut source)


def intersperse(sep: A, s: NESeq[A]) -> NESeq[A]:  #383 (line in Coconut source)
    """
    intersperse :: a -> NESeq a -> NESeq a
    """  #386 (line in Coconut source)
    return NESeq(*_Seq.intersperse(sep, s))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #383 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: NESeq[A]) -> NESeq[B]:  #390 (line in Coconut source)
    """
    scanl :: (a -> b -> a) -> a -> NESeq b -> NESeq a
    """  #393 (line in Coconut source)
    return NESeq(*_Seq.scanl(func, init, s))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #390 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[A, A], A], s: NESeq[A]) -> NESeq[A]:  #397 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NESeq a -> NESeq a
    """  #400 (line in Coconut source)
    return NESeq(*_Seq.scanl1(func, s))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #397 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, s: NESeq[A]) -> NESeq[B]:  #404 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> NESeq a -> NESeq b
    """  #407 (line in Coconut source)
    return NESeq(*_Seq.scanr(func, init, s))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #404 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[A, A], A], s: NESeq[A]) -> NESeq[A]:  #411 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NESeq a -> NESeq a
    """  #414 (line in Coconut source)
    return NESeq(*_Seq.scanr1(func, s))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #411 (line in Coconut source)


def sort(s: NESeq[A]) -> NESeq[A]:  #418 (line in Coconut source)
    """
    sort :: Ord a => NESeq a -> NESeq a
    """  #421 (line in Coconut source)
    return NESeq(*_Seq.sort(s))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #418 (line in Coconut source)


def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: NESeq[A]) -> NESeq[A]:  #425 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NESeq a -> NESeq a
    """  #428 (line in Coconut source)
    return NESeq(*_Seq.sortBy(cmp, s))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #425 (line in Coconut source)


def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: NESeq[A]) -> NESeq[A]:  #432 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NESeq a -> NESeq a
    """  #435 (line in Coconut source)
    return NESeq(*_Seq.sortOn(key, s))  #436 (line in Coconut source)


#: unstableSort, unstableSortBy, unstableSortOn (which are stable here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #432 (line in Coconut source)


unstableSort = sort  #440 (line in Coconut source)
unstableSortBy = sortBy  #441 (line in Coconut source)
unstableSortOn = sortOn  #442 (line in Coconut source)


# Zips:


@_coconut_tco  #448 (line in Coconut source)
def zip(s: NESeq[A], t: NESeq[B]) -> NESeq[(_coconut.typing.Tuple[A, B])]:  #448 (line in Coconut source)
    """
    zip :: NESeq a -> NESeq b -> NESeq (a, b)
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)(lambda x, y: (x, y), s, t)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #448 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[A, B], C], s: NESeq[A], t: NESeq[B]) -> NESeq[C]:  #455 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NESeq a -> NESeq b -> NESeq c
    """  #458 (line in Coconut source)
    return NESeq(*_Seq.zipWith(func, s, t))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #455 (line in Coconut source)


def zip3(s: NESeq[T.Any], t: NESeq[T.Any], u: NESeq[T.Any]) -> NESeq[T.Any]:  #462 (line in Coconut source)
    """
    zip3 :: NESeq a -> NESeq b -> NESeq c -> NESeq (a, b, c)
    """  #465 (line in Coconut source)
    return NESeq(*_Seq.zip3(s, t, u))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #462 (line in Coconut source)


def zipWith3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], C], s: NESeq[T.Any], t: NESeq[T.Any], u: NESeq[T.Any]) -> NESeq[C]:  #469 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> NESeq a -> NESeq b -> NESeq c -> NESeq d
    """  #472 (line in Coconut source)
    return NESeq(*_Seq.zipWith3(func, s, t, u))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #469 (line in Coconut source)


def zip4(s: NESeq[T.Any], t: NESeq[T.Any], u: NESeq[T.Any], v: NESeq[T.Any]) -> NESeq[T.Any]:  #476 (line in Coconut source)
    """
    zip4 :: NESeq a -> NESeq b -> NESeq c -> NESeq d -> NESeq (a, b, c, d)
    """  #479 (line in Coconut source)
    return NESeq(*_Seq.zip4(s, t, u, v))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #476 (line in Coconut source)


def zipWith4(  #483 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], C], s: NESeq[T.Any], t: NESeq[T.Any], u: NESeq[T.Any], v: NESeq[T.Any]  #484 (line in Coconut source)
    ) -> NESeq[C]:  #485 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> NESeq a -> NESeq b -> NESeq c -> NESeq d -> NESeq e
    """  #488 (line in Coconut source)
    return NESeq(*_Seq.zipWith4(func, s, t, u, v))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #483 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def unzip(s: NESeq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[NESeq[A], NESeq[B]]):  #492 (line in Coconut source)
    """
    unzip :: NESeq (a, b) -> (NESeq a, NESeq b)
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(unzipWith)(ident, s)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #492 (line in Coconut source)


def unzipWith(func: _coconut.typing.Callable[[C], (_coconut.typing.Tuple[A, B])], s: NESeq[C]) -> (_coconut.typing.Tuple[NESeq[A], NESeq[B]]):  #499 (line in Coconut source)
    """
    unzipWith :: (a -> (b, c)) -> NESeq a -> (NESeq b, NESeq c)
    """  #502 (line in Coconut source)
    _coconut_where_pairs_0 = [func(x) for x in s]  #504 (line in Coconut source)


    return (NESeq(*(x for x, _ in _coconut_where_pairs_0)), NESeq(*(y for _, y in _coconut_where_pairs_0)))  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipWith)  #499 (line in Coconut source)


__all__ = [  #507 (line in Coconut source)
    "NESeq",  #508 (line in Coconut source)
    "nonEmptySeq",  #509 (line in Coconut source)
    "toSeq",  #510 (line in Coconut source)
    "withNonEmpty",  #511 (line in Coconut source)
    "unsafeFromSeq",  #512 (line in Coconut source)
    "insertSeqAt",  #513 (line in Coconut source)
    "singleton",  #514 (line in Coconut source)
    "cons",  #515 (line in Coconut source)
    "snoc",  #516 (line in Coconut source)
    "append",  #517 (line in Coconut source)
    "fromList",  #518 (line in Coconut source)
    "fromFunction",  #519 (line in Coconut source)
    "replicate",  #520 (line in Coconut source)
    "replicateA",  #521 (line in Coconut source)
    "replicateA1",  #522 (line in Coconut source)
    "replicateM",  #523 (line in Coconut source)
    "cycleTaking",  #524 (line in Coconut source)
    "iterateN",  #525 (line in Coconut source)
    "unfoldr",  #526 (line in Coconut source)
    "unfoldl",  #527 (line in Coconut source)
    "head",  #528 (line in Coconut source)
    "tail",  #529 (line in Coconut source)
    "last",  #530 (line in Coconut source)
    "init",  #531 (line in Coconut source)
    "tails",  #532 (line in Coconut source)
    "inits",  #533 (line in Coconut source)
    "chunksOf",  #534 (line in Coconut source)
    "spanl",  #535 (line in Coconut source)
    "spanr",  #536 (line in Coconut source)
    "breakl",  #537 (line in Coconut source)
    "breakr",  #538 (line in Coconut source)
    "partition",  #539 (line in Coconut source)
    "splitAt",  #540 (line in Coconut source)
    "adjust",  #541 (line in Coconut source)
    "adjust_",  #542 (line in Coconut source)
    "update",  #543 (line in Coconut source)
    "insertAt",  #544 (line in Coconut source)
    "mapWithIndex",  #545 (line in Coconut source)
    "traverseWithIndex",  #546 (line in Coconut source)
    "traverseWithIndex1",  #547 (line in Coconut source)
    "reverse",  #548 (line in Coconut source)
    "intersperse",  #549 (line in Coconut source)
    "scanl",  #550 (line in Coconut source)
    "scanl1",  #551 (line in Coconut source)
    "scanr",  #552 (line in Coconut source)
    "scanr1",  #553 (line in Coconut source)
    "sort",  #554 (line in Coconut source)
    "sortBy",  #555 (line in Coconut source)
    "sortOn",  #556 (line in Coconut source)
    "unstableSort",  #557 (line in Coconut source)
    "unstableSortBy",  #558 (line in Coconut source)
    "unstableSortOn",  #559 (line in Coconut source)
    "zip",  #560 (line in Coconut source)
    "zipWith",  #561 (line in Coconut source)
    "zip3",  #562 (line in Coconut source)
    "zipWith3",  #563 (line in Coconut source)
    "zip4",  #564 (line in Coconut source)
    "zipWith4",  #565 (line in Coconut source)
    "unzip",  #566 (line in Coconut source)
    "unzipWith",  #567 (line in Coconut source)
    "length",  #568 (line in Coconut source)
    "lookup",  #569 (line in Coconut source)
    "index",  #570 (line in Coconut source)
    "filter_",  #571 (line in Coconut source)
    "takeWhileL",  #572 (line in Coconut source)
    "takeWhileR",  #573 (line in Coconut source)
    "dropWhileL",  #574 (line in Coconut source)
    "dropWhileR",  #575 (line in Coconut source)
    "take",  #576 (line in Coconut source)
    "drop",  #577 (line in Coconut source)
    "deleteAt",  #578 (line in Coconut source)
    "elemIndexL",  #579 (line in Coconut source)
    "elemIndexR",  #580 (line in Coconut source)
    "elemIndicesL",  #581 (line in Coconut source)
    "elemIndicesR",  #582 (line in Coconut source)
    "findIndexL",  #583 (line in Coconut source)
    "findIndexR",  #584 (line in Coconut source)
    "findIndicesL",  #585 (line in Coconut source)
    "findIndicesR",  #586 (line in Coconut source)
    "foldMapWithIndex",  #587 (line in Coconut source)
    "foldlWithIndex",  #588 (line in Coconut source)
    "foldrWithIndex"]  #589 (line in Coconut source)
