#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb234bec9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Data/GraphViz/Types/Internal/Renumber.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Internal.Renumber: names for subgraphs that don't have one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import itertools as _it  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Int  #9 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GraphID  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import Num  #10 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import numericValue  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def renumber(graph: T.Any) -> T.Any:  #13 (line in Coconut source)
    """The graph with numbers, after the largest one that there is, for its nameless subgraphs."""  #14 (line in Coconut source)
    _coconut_where_names_0 = _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [graph.graphID,], lambda: _names_in(graph))))  #16 (line in Coconut source)
    _coconut_where_numbers_0 = _it.count(  #17 (line in Coconut source)
        1 + max([0, *(n for name in _coconut_where_names_0 for n in _number_of(name))]))  #18 (line in Coconut source)


    return _coconut_tail_call_of(graph._replace)(graphStatements=_renumbered(_coconut_where_numbers_0, graph.graphStatements))  #15 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renumber)  #13 (line in Coconut source)


def _names_in(graph: T.Any) -> _coconut.typing.Iterable[Maybe[GraphID]]:  #22 (line in Coconut source)
    return (name  #23 (line in Coconut source)
        for item in graph.__items__()  #24 (line in Coconut source)
        if hasattr(item, "__items__")  #25 (line in Coconut source)
        for name in _coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [item.subGraphID,], lambda: _names_in(item))) for item in (item,))))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #22 (line in Coconut source)


def _number_of(name: Maybe[GraphID]) -> _coconut.typing.Sequence[int]:  #30 (line in Coconut source)
    _coconut_case_match_to_0 = name  #31 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #32 (line in Coconut source)
        x = _coconut.unmatched  #32 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #32 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #32 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #32 (line in Coconut source)
            _coconut_case_match_check_0 = True  #32 (line in Coconut source)
    if _coconut_case_match_check_0:  #32 (line in Coconut source)
        x = _coconut_match_set_name_x  #32 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
        return [n.x for n in [numericValue(x),] if (isinstance)(n, Just)]  #32 (line in Coconut source)
    return []  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_of)  #30 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _renumbered(numbers: T.Iterator[int], x: T.Any) -> T.Any:  #36 (line in Coconut source)
        """Canonical statements, or generalised ones, or a subgraph."""  #36 (line in Coconut source)

        _coconut_case_x_0 = x  #39 (line in Coconut source)
        if hasattr(_coconut_case_x_0, "subGraphs"):  #39 (line in Coconut source)
            return _coconut_case_x_0._replace(subGraphs=[_renumbered(numbers, sub) for sub in _coconut_case_x_0.subGraphs])  #40 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #41 (line in Coconut source)
        if hasattr(_coconut_case_x_1, "subGraph"):  #41 (line in Coconut source)
            return _coconut_case_x_1._replace(subGraph=_renumbered(numbers, _coconut_case_x_1.subGraph))  #42 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #43 (line in Coconut source)
        if hasattr(_coconut_case_x_2, "subGraphStmts"):  #43 (line in Coconut source)
            return _coconut_case_x_2._replace(  #44 (line in Coconut source)
                subGraphID=_name(numbers, _coconut_case_x_2.subGraphID),  #45 (line in Coconut source)
                subGraphStmts=_renumbered(numbers, _coconut_case_x_2.subGraphStmts))  #46 (line in Coconut source)
        if _coconut.isinstance(x, list):  #48 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #48 (line in Coconut source)
            return [_renumbered(numbers, statement) for statement in _coconut_case_x_3]  #49 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #51 (line in Coconut source)
        return _coconut_case_x_4  #51 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 numbers, x', {"numbers": 'T.Iterator[int]', "x": 'T.Any', "return": 'T.Any'})  #36 (line in Coconut source)
    def _renumbered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """Canonical statements, or generalised ones, or a subgraph."""  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("numbers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("numbers")  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_1  #39 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)
                if hasattr(x, "subGraphs"):  #39 (line in Coconut source)

                    return _coconut_tail_call_of(x._replace)(subGraphs=[_renumbered(numbers, sub) for sub in x.subGraphs])  #40 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("numbers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("numbers")  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_3  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)
                if hasattr(x, "subGraph"):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(x._replace)(subGraph=_renumbered(numbers, x.subGraph))  #42 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("numbers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("numbers")  #43 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_5  #43 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)
                if hasattr(x, "subGraphStmts"):  #43 (line in Coconut source)

                    return _coconut_tail_call_of(x._replace)(  #44 (line in Coconut source)
                        subGraphID=_name(numbers, x.subGraphID),  #45 (line in Coconut source)
                        subGraphStmts=_renumbered(numbers, x.subGraphStmts))  #46 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("numbers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("numbers")  #48 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_7  #48 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, list):  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return [_renumbered(numbers, statement) for statement in x]  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return x  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _renumbered', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _name(numbers: T.Iterator[int], name: Maybe[GraphID]) -> Maybe[GraphID]:  #54 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #56 (line in Coconut source)
            return Just(Num(Int(next(numbers))))  #56 (line in Coconut source)
        return name  #57 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 numbers, name', {"numbers": 'T.Iterator[int]', "name": 'Maybe[GraphID]', "return": 'Maybe[GraphID]'})  #54 (line in Coconut source)
    def _name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("numbers" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #56 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_1 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #56 (line in Coconut source)
                        _coconut_match_check_1 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #56 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Num(Int(next(numbers))))  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #57 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_12  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                name = _coconut_match_set_name_name  #57 (line in Coconut source)

                return name  #57 (line in Coconut source)



        if not _coconut_match_check_1:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #54 (line in Coconut source)




__all__ = [  #60 (line in Coconut source)
    "renumber",]  #61 (line in Coconut source)
