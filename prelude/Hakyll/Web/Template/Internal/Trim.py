#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ad41ac2

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../../prelude-source/Hakyll/Web/Template/Internal/Trim.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Template.Internal.Trim (the hakyll package): what $- and -$ mean,
which is that there are no spaces before or after them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.Hakyll.Web.Template.Internal.Element import Chunk  #8 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import For  #8 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import If  #8 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateElement  #8 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimL  #8 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimR  #8 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    def _follows(wanted: type, trims: bool, element: TemplateElement) -> bool:  #18 (line in Coconut source)
        """Whether the text after an element has to be trimmed, given that for the text before it."""  #18 (line in Coconut source)

        if _coconut.bool():  #25 (line in Coconut source)
            _coconut_case_element_0 = _coconut_sentinel  #21 (line in Coconut source)
            return trims or (isinstance)(_coconut_case_element_0, wanted)  #25 (line in Coconut source)
        return False  #26 (line in Coconut source)


else:  #18 (line in Coconut source)
    @_coconut_match_params('0 wanted, trims, element', {"wanted": 'type', "trims": 'bool', "element": 'TemplateElement', "return": 'bool'})  #18 (line in Coconut source)
    def _follows(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """Whether the text after an element has to be trimmed, given that for the text before it."""  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("trims" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("element" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("trims")  #21 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("element")  #21 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_0  #21 (line in Coconut source)
                _coconut_match_set_name_trims = _coconut_match_temp_1  #21 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (TrimL, TrimR)):  #21 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_2  #21 (line in Coconut source)
                    if not _coconut_match_kwargs:  #21 (line in Coconut source)
                        _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #21 (line in Coconut source)
                trims = _coconut_match_set_name_trims  #21 (line in Coconut source)
                element = _coconut_match_set_name_element  #21 (line in Coconut source)

                return trims or (isinstance)(element, wanted)  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 3:  #26 (line in Coconut source)
                if not _coconut_match_kwargs:  #26 (line in Coconut source)
                    _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)

                return False  #26 (line in Coconut source)



        if _coconut_match_check_0 is False:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _follows', _coconut_match_args, _coconut_match_kwargs)  #18 (line in Coconut source)




def trim(elements: _coconut.typing.Sequence[TemplateElement]) -> T.List[TemplateElement]:  #29 (line in Coconut source)
    """
    trim :: [TemplateElement] -> [TemplateElement]
    """  #32 (line in Coconut source)
    after = list(scan(_coconut_partial(_follows, TrimR), elements, False))  #33 (line in Coconut source)
    before = list(scan(_coconut_partial(_follows, TrimL), reversed(elements), False))[::-1]  #34 (line in Coconut source)
    return [element for element in  #35 (line in Coconut source)
        [_trimmed(element, after[i], before[i + 1])  #36 (line in Coconut source)
        for i, element in enumerate(elements)  #37 (line in Coconut source)
        if not ((isinstance)(element, (TrimL, TrimR)))] if  #38 (line in Coconut source)
        element != Chunk("")]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #29 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def _trimmed(element: TemplateElement, start: bool, end: bool) -> TemplateElement:  #42 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, For, 'For', 3)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut.isinstance(element, Chunk):  #44 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(element))[0]  #44 (line in Coconut source)
            _coconut_where_without_start_0 = text.lstrip() if start else text  #45 (line in Coconut source)
            _coconut_where_without_end_0 = _coconut_where_without_start_0.rstrip() if end else _coconut_where_without_start_0  #46 (line in Coconut source)
            return Chunk(_coconut_where_without_end_0)  #44 (line in Coconut source)

        if _coconut.isinstance(element, If):  #47 (line in Coconut source)
            condition = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[0]  #47 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[1]  #47 (line in Coconut source)
            otherwise = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[2]  #47 (line in Coconut source)
            return If(  #47 (line in Coconut source)
                condition, trim(_coconut_case_body_0), otherwise.__fmap__(trim))  #48 (line in Coconut source)
        if _coconut.isinstance(element, For):  #50 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[0]  #50 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[1]  #50 (line in Coconut source)
            separator = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[2]  #50 (line in Coconut source)
            return For(  #50 (line in Coconut source)
                items, trim(_coconut_case_body_1), separator.__fmap__(trim))  #51 (line in Coconut source)
        return element  #53 (line in Coconut source)


else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('0 element, start, end', {"element": 'TemplateElement', "start": 'bool', "end": 'bool', "return": 'TemplateElement'})  #42 (line in Coconut source)
    def _trimmed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_1:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #44 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #44 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_4  #44 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_5  #44 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_1 = True  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #44 (line in Coconut source)
                        _coconut_match_check_1 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Chunk, 'Chunk', 1, ())  #44 (line in Coconut source)
            if _coconut_match_check_1:  #44 (line in Coconut source)
                text = _coconut_match_set_name_text  #44 (line in Coconut source)
                start = _coconut_match_set_name_start  #44 (line in Coconut source)
                end = _coconut_match_set_name_end  #44 (line in Coconut source)

                _coconut_where_without_start_0 = text.lstrip() if start else text  #45 (line in Coconut source)
                _coconut_where_without_end_0 = _coconut_where_without_start_0.rstrip() if end else _coconut_where_without_start_0  #46 (line in Coconut source)
                return _coconut_tail_call_of(Chunk)(_coconut_where_without_end_0)  #44 (line in Coconut source)


        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 3:  #47 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, If if TYPE_CHECKING or _coconut_type(If) is _coconut_type else _coconut_checkable(If)):  #47 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, If, 'If', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_8[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[1]  #47 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_8[2]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_1 = True  #47 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #47 (line in Coconut source)
                        _coconut_match_check_1 = None  #47 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, If, 'If', 3, ())  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #47 (line in Coconut source)
                body = _coconut_match_set_name_body  #47 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #47 (line in Coconut source)

                return _coconut_tail_call_of(If)(  #47 (line in Coconut source)
                    condition, trim(body), otherwise.__fmap__(trim))  #48 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 3:  #50 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, For if TYPE_CHECKING or _coconut_type(For) is _coconut_type else _coconut_checkable(For)):  #50 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, For, 'For', 3)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_10[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_10[1]  #50 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_10[2]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #50 (line in Coconut source)
                        _coconut_match_check_1 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, For, 'For', 3, ())  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                items = _coconut_match_set_name_items  #50 (line in Coconut source)
                body = _coconut_match_set_name_body  #50 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #50 (line in Coconut source)

                return _coconut_tail_call_of(For)(  #50 (line in Coconut source)
                    items, trim(body), separator.__fmap__(trim))  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("element" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_match_args[0]  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                element = _coconut_match_set_name_element  #53 (line in Coconut source)

                return element  #53 (line in Coconut source)



        if not _coconut_match_check_1:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trimmed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #42 (line in Coconut source)




__all__ = [  #56 (line in Coconut source)
    "trim",]  #57 (line in Coconut source)
