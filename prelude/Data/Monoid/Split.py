#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac5e64e8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Monoid/Split.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Split (the monoid-extras package): a monoid with a place that
splits it, and stays where it is as more is joined to either side.

    M("ab") <> split <> M("cd") == Splits("ab", "cd")
    unsplit(M("ab") <> split <> M("cd")) == "abcd"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Foldable  #12 (line in Coconut source)
from prelude.base.deriving import Functor  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import Traversable  #12 (line in Coconut source)
from prelude.Data.Monoid.Action import act  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Split: 'Split[_coconut.typing.Any]'  #17 (line in Coconut source)
@deriving(Read, Functor, Foldable, Traversable)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Split'))  #17 (line in Coconut source)
class _coconut_union_Split(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data Split m = M m | m :| m
    -- Splits is :|, what's before the place and after it
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('M', 'Splits')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #25 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]], other: Split[_coconut_typevar_A_0]) -> Split[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #25 (line in Coconut source)
                if _coconut.isinstance(self, M):  #25 (line in Coconut source)
                    if _coconut.isinstance(other, M) or _coconut.isinstance(other, Splits):  #25 (line in Coconut source)
                        pass  #25 (line in Coconut source)
                    else:  #25 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #25 (line in Coconut source)
                elif _coconut.isinstance(self, Splits):  #25 (line in Coconut source)
                    _coconut.match_unhandled(self)  #25 (line in Coconut source)
                    if _coconut.isinstance(other, M) or _coconut.isinstance(other, Splits):  #25 (line in Coconut source)
                        pass  #25 (line in Coconut source)
                    else:  #25 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #25 (line in Coconut source)
                else:  #25 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #25 (line in Coconut source)
            if _coconut.isinstance(self, M) and _coconut.isinstance(other, M):  #27 (line in Coconut source)
                _coconut_case_x_0 = self.value  #27 (line in Coconut source)
                _coconut_case_y_0 = other.value  #27 (line in Coconut source)
                return M(mappend(_coconut_case_x_0, _coconut_case_y_0))  #27 (line in Coconut source)
            if _coconut.isinstance(self, M) and _coconut.isinstance(other, Splits):  #28 (line in Coconut source)
                _coconut_case_x_1 = self.value  #28 (line in Coconut source)
                _coconut_case_before_0 = other.before  #28 (line in Coconut source)
                _coconut_case_after_0 = other.after  #28 (line in Coconut source)
                return Splits(mappend(_coconut_case_x_1, _coconut_case_before_0), _coconut_case_after_0)  #28 (line in Coconut source)
            if _coconut.isinstance(self, Splits) and _coconut.isinstance(other, M):  #29 (line in Coconut source)
                _coconut_case_before_1 = self.before  #29 (line in Coconut source)
                _coconut_case_after_1 = self.after  #29 (line in Coconut source)
                _coconut_case_y_1 = other.value  #29 (line in Coconut source)
                return Splits(_coconut_case_before_1, mappend(_coconut_case_after_1, _coconut_case_y_1))  #29 (line in Coconut source)
            if _coconut.isinstance(self, Splits) and _coconut.isinstance(other, Splits):  #30 (line in Coconut source)
                _coconut_case_x_2 = self.before  #30 (line in Coconut source)
                _coconut_case_y_2 = self.after  #30 (line in Coconut source)
                _coconut_case_before_2 = other.before  #30 (line in Coconut source)
                _coconut_case_after_2 = other.after  #30 (line in Coconut source)
                return Splits(  #30 (line in Coconut source)
                    mappend(mappend(_coconut_case_x_2, _coconut_case_y_2), _coconut_case_before_2), _coconut_case_after_2)  #31 (line in Coconut source)

            raise _coconut.NotImplementedError  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Split[_coconut_typevar_A_0]', "return": 'Split[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #25 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if not TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], M)) if _coconut_match_args_len == 2 else False  #27 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #27 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[1]  #27 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, M))) and (_coconut.isinstance(_coconut_match_temp_1, M)):  #27 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, M, 'M', 1)  #27 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, M, 'M', 1)  #27 (line in Coconut source)
                            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #27 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #27 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_3[0]  #27 (line in Coconut source)
                                if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                    _coconut_match_check_0 = True  #27 (line in Coconut source)
                    if _coconut_match_check_0:  #27 (line in Coconut source)
                        x = _coconut_match_set_name_x  #27 (line in Coconut source)
                        y = _coconut_match_set_name_y  #27 (line in Coconut source)

                        return M(mappend(x, y))  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #28 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #28 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[1]  #28 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, M))) and (_coconut.isinstance(_coconut_match_temp_5, Splits)):  #28 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, M, 'M', 1)  #28 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Splits, 'Splits', 2)  #28 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #28 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_6[0]  #28 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_7[0]  #28 (line in Coconut source)
                                _coconut_match_set_name_after = _coconut_match_temp_7[1]  #28 (line in Coconut source)
                                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                    _coconut_match_check_0 = True  #28 (line in Coconut source)
                    if _coconut_match_check_0:  #28 (line in Coconut source)
                        x = _coconut_match_set_name_x  #28 (line in Coconut source)
                        before = _coconut_match_set_name_before  #28 (line in Coconut source)
                        after = _coconut_match_set_name_after  #28 (line in Coconut source)

                        return Splits(mappend(x, before), after)  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if not TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Splits)) if _coconut_match_args_len == 2 else False  #29 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #29 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #29 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #29 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1]  #29 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Splits))) and (_coconut.isinstance(_coconut_match_temp_9, M)):  #29 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Splits, 'Splits', 2)  #29 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, M, 'M', 1)  #29 (line in Coconut source)
                            if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #29 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_10[0]  #29 (line in Coconut source)
                                _coconut_match_set_name_after = _coconut_match_temp_10[1]  #29 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_11[0]  #29 (line in Coconut source)
                                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                    _coconut_match_check_0 = True  #29 (line in Coconut source)
                    if _coconut_match_check_0:  #29 (line in Coconut source)
                        before = _coconut_match_set_name_before  #29 (line in Coconut source)
                        after = _coconut_match_set_name_after  #29 (line in Coconut source)
                        y = _coconut_match_set_name_y  #29 (line in Coconut source)

                        return Splits(before, mappend(after, y))  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #30 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #30 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #30 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1]  #30 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Splits))) and (_coconut.isinstance(_coconut_match_temp_13, Splits)):  #30 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Splits, 'Splits', 2)  #30 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Splits, 'Splits', 2)  #30 (line in Coconut source)
                            if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #30 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_14[0]  #30 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_14[1]  #30 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_15[0]  #30 (line in Coconut source)
                                _coconut_match_set_name_after = _coconut_match_temp_15[1]  #30 (line in Coconut source)
                                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
                    if _coconut_match_check_0:  #30 (line in Coconut source)
                        x = _coconut_match_set_name_x  #30 (line in Coconut source)
                        y = _coconut_match_set_name_y  #30 (line in Coconut source)
                        before = _coconut_match_set_name_before  #30 (line in Coconut source)
                        after = _coconut_match_set_name_after  #30 (line in Coconut source)

                        return Splits(  #30 (line in Coconut source)
                            mappend(mappend(x, y), before), after)  #31 (line in Coconut source)


            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




    @staticmethod  #34 (line in Coconut source)
    def __mempty__() -> Split:  #35 (line in Coconut source)
        return M(mempty)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __act__(self: _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]], x: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        return _coconut_tail_call_of(act)(unsplit(self), x)  #37 (line in Coconut source)


    #: split :: Monoid m => Split m

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_M(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('value',)  #22 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_M(_coconut.NamedTuple("M", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class M(_coconut_union_Split[_coconut_typevar_A_0], _coconut_data_fields_M[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('value',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        value: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Splits(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('before', 'after')  #23 (line in Coconut source)
        def __new__(cls, before: '_coconut_typevar_A_0', after: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def before(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def after(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Splits(_coconut.NamedTuple("Splits", [("before", '_coconut_typevar_A_0'), ("after", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Splits(_coconut_union_Split[_coconut_typevar_A_0], _coconut_data_fields_Splits[_coconut_typevar_A_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('before', 'after')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        before: _coconut_typevar_A_0  #23 (line in Coconut source)
        after: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #23 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    Split: _coconut.typing.TypeAlias = _coconut.typing.Union[M[_coconut_typevar_A_0], Splits[_coconut_typevar_A_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Split.__union_variants__ = (M, Splits)  #17 (line in Coconut source)
    _coconut_union_Split.__union__ = _coconut_union_Split  #17 (line in Coconut source)
    Split = _coconut_union_Split  #17 (line in Coconut source)

split = Splits(mempty, mempty)  #41 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def unsplit(x: Split[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #44 (line in Coconut source)
        """
    unsplit :: Semigroup m => Split m -> m
    """  #44 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #44 (line in Coconut source)
            if _coconut.isinstance(x, M) or _coconut.isinstance(x, Splits):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(x)  #44 (line in Coconut source)
        if _coconut.isinstance(x, M):  #49 (line in Coconut source)
            _coconut_case_x_3 = x.value  #49 (line in Coconut source)
            return _coconut_case_x_3  #49 (line in Coconut source)
        if _coconut.isinstance(x, Splits):  #50 (line in Coconut source)
            before = x.before  #50 (line in Coconut source)
            after = x.after  #50 (line in Coconut source)
            return mappend(before, after)  #50 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('1 x')  #44 (line in Coconut source)
    def unsplit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    unsplit :: Semigroup m => Split m -> m
    """  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, M):  #49 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, M, 'M', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)

                return x  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Splits):  #50 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Splits, 'Splits', 2)  #50 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_19[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_19[1]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                before = _coconut_match_set_name_before  #50 (line in Coconut source)
                after = _coconut_match_set_name_after  #50 (line in Coconut source)

                return _coconut_tail_call_of(mappend)(before, after)  #50 (line in Coconut source)



        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unsplit[A]', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




__all__ = ["Split", "M", "Splits", "split", "unsplit"]  #53 (line in Coconut source)
