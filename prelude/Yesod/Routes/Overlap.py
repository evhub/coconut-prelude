#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb3aad0f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Routes/Overlap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Routes.Overlap: finding routes that the same path could lead to.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Nothing  #5 (line in Coconut source)
from prelude.Yesod.Routes.TH import Dispatch  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import FlatResource  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import Methods  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import Piece  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceTree  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import Static  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import Subsite  #6 (line in Coconut source)
from prelude.Yesod.Routes.TH import flatten  #6 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
    def _has_suffix(dispatch: Dispatch[_coconut_typevar_A_0]) -> bool:  #18 (line in Coconut source)
        """Whether a route's path can go on after its pieces."""  #18 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #18 (line in Coconut source)
            if _coconut.isinstance(dispatch, _coconut.unhandled_data_type(Subsite, 2)[0] or Subsite):  #18 (line in Coconut source)
                pass  #18 (line in Coconut source)
            elif _coconut.isinstance(dispatch, _coconut.unhandled_data_type(Methods, 2)[0] or Methods):  #18 (line in Coconut source)
                _coconut.match_unhandled(dispatch)  #18 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Methods)(dispatch))[0]  #18 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #18 (line in Coconut source)
                    pass  #18 (line in Coconut source)
                else:  #18 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #18 (line in Coconut source)
            else:  #18 (line in Coconut source)
                _coconut.match_must_be_total(dispatch)  #18 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.isinstance(dispatch, Methods) and _coconut.bool():  #21 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Methods)(dispatch))[0]  #21 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #21 (line in Coconut source)
            return False  #21 (line in Coconut source)
        if (_coconut.isinstance(dispatch, Methods) or _coconut.isinstance(dispatch, Subsite)) and _coconut.bool():  #22 (line in Coconut source)
            return True  #22 (line in Coconut source)


        raise _coconut.NotImplementedError  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    @_coconut_match_params('1 dispatch', {"return": 'bool'})  #18 (line in Coconut source)
    def _has_suffix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """Whether a route's path can go on after its pieces."""  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        if not TYPE_CHECKING:  #18 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods)):  #21 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #21 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[0]  #21 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #21 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #21 (line in Coconut source)
                                if not _coconut_match_kwargs:  #21 (line in Coconut source)
                                    _coconut_match_check_0 = True  #21 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #21 (line in Coconut source)
                                _coconut_match_check_0 = None  #21 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Methods, 'Methods', 2, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)

                return False  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #22 (line in Coconut source)
                if not _coconut_match_kwargs:  #22 (line in Coconut source)
                    _coconut_match_check_0 = True  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                _coconut_match_check_0 = False  #22 (line in Coconut source)
                if not _coconut_match_check_0:  #22 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #22 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Methods, 'Methods', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #22 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #22 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #22 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #22 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #22 (line in Coconut source)
                                    _coconut_match_check_0 = True  #22 (line in Coconut source)

                if not _coconut_match_check_0:  #22 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_4  #22 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Subsite if TYPE_CHECKING or _coconut_type(Subsite) is _coconut_type else _coconut_checkable(Subsite)):  #22 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)

            if _coconut_match_check_0:  #22 (line in Coconut source)

                return True  #22 (line in Coconut source)



        if not _coconut_match_check_0:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_suffix[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #18 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #25 (line in Coconut source)

def _pieces(r: FlatResource[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[Piece[_coconut_typevar_A_1]]:  #25 (line in Coconut source)
    return [*(piece for parent in r.frParentDetails for piece in parent.pdPieces),  #26 (line in Coconut source)
        *r.frPieces]  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #25 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #31 (line in Coconut source)
    def _same_piece(x: Piece[_coconut_typevar_A_2], y: Piece[_coconut_typevar_A_2]) -> bool:  #31 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Static, 'Static', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        if _coconut.isinstance(x, Static) and _coconut.isinstance(y, Static):  #33 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Static)(x))[0]  #33 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Static)(y))[0]  #33 (line in Coconut source)
            return _coconut_case_x_0 == _coconut_case_y_0  #33 (line in Coconut source)
        return True  #34 (line in Coconut source)


else:  #31 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"return": 'bool'})  #31 (line in Coconut source)
    def _same_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        if not _coconut_match_check_1:  #33 (line in Coconut source)
            if _coconut_match_args_len == 2:  #33 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #33 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #33 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Static if TYPE_CHECKING or _coconut_type(Static) is _coconut_type else _coconut_checkable(Static))) and (_coconut.isinstance(_coconut_match_temp_11, Static if TYPE_CHECKING or _coconut_type(Static) is _coconut_type else _coconut_checkable(Static))):  #33 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Static, 'Static', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Static, 'Static', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #33 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #33 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[0]  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_1 = True  #33 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #33 (line in Coconut source)
                        _coconut_match_check_1 = None  #33 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Static, 'Static', 1, ())  #33 (line in Coconut source)
            if _coconut_match_check_1:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                y = _coconut_match_set_name_y  #33 (line in Coconut source)

                return x == y  #33 (line in Coconut source)

        if not _coconut_match_check_1:  #34 (line in Coconut source)
            if _coconut_match_args_len == 2:  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_1 = True  #34 (line in Coconut source)
            if _coconut_match_check_1:  #34 (line in Coconut source)

                return True  #34 (line in Coconut source)



        if not _coconut_match_check_1:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_piece[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #31 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def _overlap(x: FlatResource[_coconut_typevar_A_3], y: FlatResource[_coconut_typevar_A_3]) -> bool:  #37 (line in Coconut source)
    _coconut_where_xs_0 = _pieces(x)  #42 (line in Coconut source)
    _coconut_where_ys_0 = _pieces(y)  #43 (line in Coconut source)


    if TYPE_CHECKING:  #37 (line in Coconut source)
        return (all((_same_piece(p, q) for p, q in zip(_coconut_where_xs_0, _coconut_where_ys_0))) and  #38 (line in Coconut source)
            (len(_coconut_where_xs_0) >= len(_coconut_where_ys_0) or _has_suffix(x.frDispatch))  #39 (line in Coconut source)
            and (len(_coconut_where_ys_0) >= len(_coconut_where_xs_0) or _has_suffix(y.frDispatch)))  #40 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_tail_operand_0 = all((_same_piece(p, q) for p, q in zip(_coconut_where_xs_0, _coconut_where_ys_0)))  #38 (line in Coconut source)
        if not _coconut_tail_operand_0:  #39 (line in Coconut source)
            return _coconut_tail_operand_0  #39 (line in Coconut source)
        if not (len(_coconut_where_xs_0) >= len(_coconut_where_ys_0)):  #39 (line in Coconut source)
            _coconut_tail_operand_0 = _has_suffix(x.frDispatch)  #39 (line in Coconut source)
            if not _coconut_tail_operand_0:  #39 (line in Coconut source)
                return _coconut_tail_operand_0  #39 (line in Coconut source)
        _coconut_tail_operand_0 = len(_coconut_where_ys_0) >= len(_coconut_where_xs_0)  #40 (line in Coconut source)
        if _coconut_tail_operand_0:  #40 (line in Coconut source)
            return _coconut_tail_operand_0  #40 (line in Coconut source)
        return _coconut_tail_call_of(_has_suffix)(y.frDispatch)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlap)  #37 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #46 (line in Coconut source)

def _full_name(r: FlatResource[_coconut_typevar_A_4]) -> str:  #46 (line in Coconut source)
    return "/".join([*map(((lambda _coconut_obj: _coconut_obj.pdName) if TYPE_CHECKING else _coconut.operator.attrgetter("pdName")), r.frParentDetails), r.frName])  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_full_name)  #46 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #50 (line in Coconut source)

def findOverlapNames(trees: _coconut.typing.Sequence[ResourceTree[_coconut_typevar_A_5]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #50 (line in Coconut source)
    """
    findOverlapNames :: [ResourceTree t] -> [(String, String)]
    -- the names of each two routes that overlap, unless one says with a ! that
    --  it may
    """  #55 (line in Coconut source)
    _coconut_where_checked_0 = [r for r in flatten(trees) if r.frCheck]  #62 (line in Coconut source)


    return [  #56 (line in Coconut source)
        (_full_name(x), _full_name(y))  #57 (line in Coconut source)
        for i, x in enumerate(_coconut_where_checked_0)  #58 (line in Coconut source)
        for y in _coconut_where_checked_0[i + 1:]  #59 (line in Coconut source)
        if _overlap(x, y)]  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOverlapNames)  #50 (line in Coconut source)


__all__ = ["findOverlapNames",]  #65 (line in Coconut source)
