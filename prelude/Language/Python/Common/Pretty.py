#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc854ee90

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Common/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Common.Pretty: turns syntax into text, with Text.PrettyPrint's
documents, which this module has too.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.Text import PrettyPrint as _PrettyPrint  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.PrettyPrint")  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Text.PrettyPrint import *  # NOQA (re-exported)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import double  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import equals  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import comma  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import hsep  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import integer  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import punctuate  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import render  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import space  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #16 (line in Coconut source)


class Pretty():  #19 (line in Coconut source)
    """
    class Pretty a where
        pretty :: a -> Doc
    """  #23 (line in Coconut source)

    def __pretty__(self) -> Doc:  #25 (line in Coconut source)
        raise NotImplementedError(f"{type(self).__name__} doesn't define __pretty__")  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def pretty(x: T.Any) -> Doc:  #29 (line in Coconut source)
        """
    pretty :: Pretty a => a -> Doc
    -- nothing for Nothing, and the value of a Just
    """  #29 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_item_0 = x  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #35 (line in Coconut source)
            return method(_coconut_case_x_0, "__pretty__")()  #35 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #36 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #36 (line in Coconut source)
            return pretty(_coconut_case_x_1)  #36 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #37 (line in Coconut source)
            return empty  #37 (line in Coconut source)
        if _coconut.isinstance(x, str):  #38 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #38 (line in Coconut source)
            return text(_coconut_case_x_2)  #38 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #39 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #39 (line in Coconut source)
            return text(str(_coconut_case_x_3))  #39 (line in Coconut source)
        if _coconut.isinstance(x, int):  #40 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #40 (line in Coconut source)
            return integer(_coconut_case_x_4)  #40 (line in Coconut source)
        if _coconut.isinstance(x, float):  #41 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #41 (line in Coconut source)
            return double(_coconut_case_x_5)  #41 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Doc'})  #29 (line in Coconut source)
    def pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    pretty :: Pretty a => a -> Doc
    -- nothing for Nothing, and the value of a Just
    """  #29 (line in Coconut source)
        while True:  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                    if (defines)(_coconut_match_temp_0, "__pretty__"):  #35 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__pretty__"))()  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #36 (line in Coconut source)
                            _coconut_match_check_0 = None  #36 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)

                    try:  #36 (line in Coconut source)
                        _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #36 (line in Coconut source)
                    except _coconut.NameError:  #36 (line in Coconut source)
                        _coconut_tre_check_0 = False  #36 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #36 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #36 (line in Coconut source)
                        continue  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        return _coconut_tail_call_of(pretty)(x)  #36 (line in Coconut source)


            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #37 (line in Coconut source)
                            _coconut_match_check_0 = None  #37 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)

                    return empty  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, str):  #38 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)

                    return _coconut_tail_call_of(text)(x)  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, bool):  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)

                    return _coconut_tail_call_of(text)(str(x))  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, int):  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)

                    return _coconut_tail_call_of(integer)(x)  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, float):  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)

                    return _coconut_tail_call_of(double)(x)  #41 (line in Coconut source)



            if not _coconut_match_check_0:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def pretty', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #29 (line in Coconut source)
            return None  #29 (line in Coconut source)

    _coconut_recursive_func_0 = pretty  #29 (line in Coconut source)



@_coconut_tco  #44 (line in Coconut source)
def prettyText(x: T.Any) -> str:  #44 (line in Coconut source)
    """
    prettyText :: Pretty a => a -> String
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(render)(pretty(x))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyText)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def prettyPrefix(maxLen: int, x: T.Any) -> Doc:  #51 (line in Coconut source)
    """
    prettyPrefix :: Pretty a => Int -> a -> Doc
    -- only the start of it, if it's longer than that
    """  #55 (line in Coconut source)
    _coconut_where_full_0 = prettyText(x)  #57 (line in Coconut source)


    if len(_coconut_where_full_0) <= maxLen:  #56 (line in Coconut source)
        return _coconut_tail_call_of(text)(_coconut_where_full_0)  #56 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(text(_coconut_where_full_0[:maxLen]), text("..."))  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrefix)  #51 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def parensIf(test: _coconut.typing.Callable[[_coconut_typevar_A_0], bool], x: _coconut_typevar_A_0) -> Doc:  #60 (line in Coconut source)
    """
    parensIf :: Pretty a => (a -> Bool) -> a -> Doc
    """  #63 (line in Coconut source)
    if test(x):  #64 (line in Coconut source)
        return _coconut_tail_call_of(parens)(pretty(x))  #64 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(x)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parensIf)  #60 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    def perhaps(x: Maybe[T.Any], doc: Doc) -> Doc:  #67 (line in Coconut source)
        """
    perhaps :: Pretty a => Maybe a -> Doc -> Doc
    -- the document, if there's something
    """  #67 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #67 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(x)  #67 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #73 (line in Coconut source)
            return empty  #73 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #74 (line in Coconut source)
            return doc  #74 (line in Coconut source)


        raise _coconut.NotImplementedError  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('1 x, doc', {"x": 'Maybe[T.Any]', "doc": 'Doc', "return": 'Doc'})  #67 (line in Coconut source)
    def perhaps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    perhaps :: Pretty a => Maybe a -> Doc -> Doc
    -- the document, if there's something
    """  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 2:  #73 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #73 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #73 (line in Coconut source)
                        _coconut_match_check_1 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)

                return empty  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("doc" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("doc")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #74 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    _coconut_match_set_name_doc = _coconut_match_temp_12  #74 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #74 (line in Coconut source)
                        _coconut_match_check_1 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #74 (line in Coconut source)

                return doc  #74 (line in Coconut source)



        if not _coconut_match_check_1:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def perhaps', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #67 (line in Coconut source)




@_coconut_tco  #77 (line in Coconut source)
def commaList(xs: _coconut.typing.Iterable[T.Any]) -> Doc:  #77 (line in Coconut source)
    """
    commaList :: Pretty a => [a] -> Doc
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of((hsep))(  #81 (line in Coconut source)
        (punctuate)(comma,  #84 (line in Coconut source)
        (map)(pretty, xs)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaList)  #77 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def equalsList(xs: _coconut.typing.Iterable[T.Any]) -> Doc:  #89 (line in Coconut source)
    """
    equalsList :: Pretty a => [a] -> Doc
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of((hsep))(  #93 (line in Coconut source)
        (punctuate)((_coconut_op_U3c_U3e)(space, equals),  #96 (line in Coconut source)
        (map)(pretty, xs)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equalsList)  #89 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "Pretty", "commaList", "equalsList", "parensIf", "perhaps", "pretty", "prettyPrefix",  #102 (line in Coconut source)
    "prettyText"]  #103 (line in Coconut source)
__all__.extend(_PrettyPrint.__all__)  # NOQA (re-exported; pyright reads this form)  #105 (line in Coconut source)
