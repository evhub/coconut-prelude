#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7377a39a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Sequence/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequence.Lens: optics for Seqs. (cons and snoc patterns are
Control.Lens's _Cons and _Snoc.)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Control.Lens.Internal import foci  #8 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #9 (line in Coconut source)
from prelude.Control.Lens.Traversal import elementsOf  #10 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversed  #10 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #11 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #11 (line in Coconut source)
from prelude.Data.Sequence import Seq  #12 (line in Coconut source)
from prelude.Data.Sequence import ViewL  #12 (line in Coconut source)
from prelude.Data.Sequence import ViewR  #12 (line in Coconut source)
from prelude.Data.Sequence import EmptyL  #12 (line in Coconut source)
from prelude.Data.Sequence import EmptyR  #12 (line in Coconut source)
from prelude.Data.Sequence import viewl  #12 (line in Coconut source)
from prelude.Data.Sequence import viewr  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    def _from_viewl(v: ViewL[T.Any]) -> Seq[T.Any]:  #15 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(EmptyL, _coconut.typing.cast(EmptyL, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #17 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #17 (line in Coconut source)
            _coconut_case_v_0 = v  #17 (line in Coconut source)
            return Seq()  #17 (line in Coconut source)
        return Seq(v[0], *v[1])  #18 (line in Coconut source)


else:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'ViewL[T.Any]', "return": 'Seq[T.Any]'})  #15 (line in Coconut source)
    def _from_viewl(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #15 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #15 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #15 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #15 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #15 (line in Coconut source)
        if not _coconut_match_check_0:  #17 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #17 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #17 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #17 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, EmptyL):  #17 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #17 (line in Coconut source)
                    if not _coconut_match_kwargs:  #17 (line in Coconut source)
                        _coconut_match_check_0 = True  #17 (line in Coconut source)
            if _coconut_match_check_0:  #17 (line in Coconut source)
                v = _coconut_match_set_name_v  #17 (line in Coconut source)

                return _coconut_tail_call_of(Seq)()  #17 (line in Coconut source)

        if not _coconut_match_check_0:  #18 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #18 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #18 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #18 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_1  #18 (line in Coconut source)
                if not _coconut_match_kwargs:  #18 (line in Coconut source)
                    _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                v = _coconut_match_set_name_v  #18 (line in Coconut source)

                return _coconut_tail_call_of(Seq)(v[0], *v[1])  #18 (line in Coconut source)



        if _coconut_match_check_0 is False:  #15 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_viewl', _coconut_match_args, _coconut_match_kwargs)  #15 (line in Coconut source)




if TYPE_CHECKING:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def _from_viewr(v: ViewR[T.Any]) -> Seq[T.Any]:  #21 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(EmptyR, _coconut.typing.cast(EmptyR, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #23 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #23 (line in Coconut source)
            _coconut_case_v_1 = v  #23 (line in Coconut source)
            return Seq()  #23 (line in Coconut source)
        return Seq(*v[0], v[1])  #24 (line in Coconut source)


#: viewL :: Iso (Seq a) (Seq b) (ViewL a) (ViewL b)
else:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'ViewR[T.Any]', "return": 'Seq[T.Any]'})  #21 (line in Coconut source)
    def _from_viewr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #21 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #21 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #21 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #21 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #21 (line in Coconut source)
        if not _coconut_match_check_1:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #23 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, EmptyR):  #23 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_2  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_1 = True  #23 (line in Coconut source)
            if _coconut_match_check_1:  #23 (line in Coconut source)
                v = _coconut_match_set_name_v  #23 (line in Coconut source)

                return _coconut_tail_call_of(Seq)()  #23 (line in Coconut source)

        if not _coconut_match_check_1:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #24 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #24 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_3  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_1 = True  #24 (line in Coconut source)
            if _coconut_match_check_1:  #24 (line in Coconut source)
                v = _coconut_match_set_name_v  #24 (line in Coconut source)

                return _coconut_tail_call_of(Seq)(*v[0], v[1])  #24 (line in Coconut source)




        if _coconut_match_check_1 is False:  #21 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_viewr', _coconut_match_args, _coconut_match_kwargs)  #21 (line in Coconut source)




viewL: Iso = iso(viewl, _from_viewl)  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)

#: viewR :: Iso (Seq a) (Seq b) (ViewR a) (ViewR b)
viewR: Iso = iso(viewr, _from_viewr)  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def slicedTo(n: int) -> IndexedTraversal:  #34 (line in Coconut source)
    """
    slicedTo :: Int -> IndexedTraversal' Int (Seq a) a
    -- the first n elements
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(sliced)(0, n)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slicedTo)  #34 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def slicedFrom(n: int) -> IndexedTraversal:  #42 (line in Coconut source)
    """
    slicedFrom :: Int -> IndexedTraversal' Int (Seq a) a
    -- all but the first n elements
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(traversed, (_coconut_complex_partial(_coconut.operator.ge, {1: n}, 2, ())))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slicedFrom)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def sliced(i: int, j: int) -> IndexedTraversal:  #50 (line in Coconut source)
    """
    sliced :: Int -> Int -> IndexedTraversal' Int (Seq a) a
    -- the elements from i up to (but not including) j
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(traversed, lambda n: i <= n < j)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliced)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def seqOf(l: Fold, s: T.Any) -> Seq[T.Any]:  #58 (line in Coconut source)
    """
    seqOf :: Getting (Seq a) s a -> s -> Seq a
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*foci(l, s))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqOf)  #58 (line in Coconut source)


__all__ = [  #65 (line in Coconut source)
    "viewL",  #66 (line in Coconut source)
    "viewR",  #67 (line in Coconut source)
    "slicedTo",  #68 (line in Coconut source)
    "slicedFrom",  #69 (line in Coconut source)
    "sliced",  #70 (line in Coconut source)
    "seqOf"]  #71 (line in Coconut source)
