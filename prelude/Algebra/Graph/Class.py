#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a11a21f

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Algebra/Graph/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Class (from the algebraic-graphs package): graphs of whatever
type they're used as.

    path([1, 2, 3]) `asTypeOf` AM.empty == AM.path([1, 2, 3])
    overlay(Relation.vertex(1), edge(2, 3)) == Relation.edges([(2, 3)]) + Relation.vertex(1)

These are placeholders, as pure(x) is, until they meet a graph of some type.
A type of your own is one if it has __overlay__, __connect__, and the static
methods __vertex__ and __mempty__ (which gives the empty graph); a tuple or a
function of graphs is one too, and so are Maybes and ().

The laws that Undirected, Reflexive, Transitive, and Preorder graphs satisfy
are Haskell classes without methods, so there's nothing here for them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

from prelude.base.classes import ByType  #19 (line in Coconut source)
from prelude.base.classes import Polymorphic  #19 (line in Coconut source)
from prelude.base.classes import _is_function  #19 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.Algebra.Graph.Internal import methodOf  #21 (line in Coconut source)
from prelude.Data.Tree import Node  #22 (line in Coconut source)
import prelude.Algebra.Graph as _G  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def _vertex_at(x: T.Any, example: T.Any) -> T.Any:  #26 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('0 x, example', {"x": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #27 (line in Coconut source)
    def _vertex_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        if TYPE_CHECKING:  #26 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #26 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #28 (line in Coconut source)
                _coconut_match_set_name_examples = _coconut_sentinel  #28 (line in Coconut source)
                x = _coconut_sentinel  #28 (line in Coconut source)
                examples = _coconut_sentinel  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("examples" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("examples")  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #28 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_1):  #28 (line in Coconut source)
                    _coconut_match_set_name_examples = _coconut_match_temp_1  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                x = _coconut_match_set_name_x  #28 (line in Coconut source)
                examples = _coconut_match_set_name_examples  #28 (line in Coconut source)

                return tuple(map(_vertex_at, x, examples)) if examples else ()  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
            if TYPE_CHECKING:  #29 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #29 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #29 (line in Coconut source)
                x = _coconut_sentinel  #29 (line in Coconut source)
                example = _coconut_sentinel  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #29 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just):  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_3[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                x = _coconut_match_set_name_x  #29 (line in Coconut source)
                example = _coconut_match_set_name_example  #29 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_vertex_at(x, example))  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #30 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #30 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #30 (line in Coconut source)
                x = _coconut_sentinel  #30 (line in Coconut source)
                f = _coconut_sentinel  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #30 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #30 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_5):  #30 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_5  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)
                f = _coconut_match_set_name_f  #30 (line in Coconut source)

                return const(vertex(x))  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #31 (line in Coconut source)
                x = _coconut_sentinel  #31 (line in Coconut source)
                example = _coconut_sentinel  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #31 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                example = _coconut_match_set_name_example  #31 (line in Coconut source)

                return _coconut_tail_call_of(methodOf(example, "__vertex__"))(x)  #31 (line in Coconut source)



        if _coconut_match_check_0 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _vertex_at:', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def _empty_at(example: T.Any) -> T.Any:  #34 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #35 (line in Coconut source)
    def _empty_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_1:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_set_name_examples = _coconut_sentinel  #36 (line in Coconut source)
                examples = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("examples" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("examples")  #36 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_8):  #36 (line in Coconut source)
                    _coconut_match_set_name_examples = _coconut_match_temp_8  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_1 = True  #36 (line in Coconut source)
            if _coconut_match_check_1:  #36 (line in Coconut source)
                examples = _coconut_match_set_name_examples  #36 (line in Coconut source)

                return tuple(map(_empty_at, examples))  #36 (line in Coconut source)

        if not _coconut_match_check_1:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #37 (line in Coconut source)
                example = _coconut_sentinel  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #37 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_10[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_1 = True  #37 (line in Coconut source)
            if _coconut_match_check_1:  #37 (line in Coconut source)
                example = _coconut_match_set_name_example  #37 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_empty_at(example))  #37 (line in Coconut source)

        if not _coconut_match_check_1:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #38 (line in Coconut source)
                f = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #38 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_11):  #38 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_11  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                f = _coconut_match_set_name_f  #38 (line in Coconut source)

                return const(empty)  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #39 (line in Coconut source)
                example = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #39 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_1 = True  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                example = _coconut_match_set_name_example  #39 (line in Coconut source)

                return _coconut_tail_call_of(methodOf(example, "__mempty__"))()  #39 (line in Coconut source)



        if _coconut_match_check_1 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _empty_at:', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




@_coconut_tco  #42 (line in Coconut source)
def _combined(name: str, op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #42 (line in Coconut source)
    """What overlay and connect do, with a function that does it for two graphs of the same type."""  #43 (line in Coconut source)
    if (isinstance)(x, Polymorphic) and (isinstance)(y, Polymorphic):  #44 (line in Coconut source)
        return _coconut_tail_call_of(ByType)(name, lambda example: op((asTypeOf)(x, example), (asTypeOf)(y, example)))  #45 (line in Coconut source)
    first: T.Any = (asTypeOf)(x, y)  #46 (line in Coconut source)
    second: T.Any = (asTypeOf)(y, first)  #47 (line in Coconut source)
    if (_is_plain_tuple)(first):  #48 (line in Coconut source)
        return tuple(map(op, first, second))  #49 (line in Coconut source)
    if (isinstance)(first, Maybe):  # type: ignore  #50 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(op, first, second)  #51 (line in Coconut source)
    if (_is_function)(first):  #52 (line in Coconut source)
        return lambda v: op(first(v), second(v))  #53 (line in Coconut source)
    return _coconut_tail_call_of(methodOf(first, f"__{name}__"))(second)  #54 (line in Coconut source)


#: empty :: Graph g => g
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #42 (line in Coconut source)


empty: T.Any = ByType("empty", _empty_at)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def vertex(x: T.Any) -> T.Any:  #61 (line in Coconut source)
    """vertex :: Graph g => Vertex g -> g"""  #62 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("vertex", _coconut_partial(_vertex_at, x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def overlay(x: T.Any, y: T.Any) -> T.Any:  #66 (line in Coconut source)
    """overlay :: Graph g => g -> g -> g"""  #67 (line in Coconut source)
    return _coconut_tail_call_of(_combined)("overlay", overlay, x, y)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def connect(x: T.Any, y: T.Any) -> T.Any:  #71 (line in Coconut source)
    """connect :: Graph g => g -> g -> g"""  #72 (line in Coconut source)
    return _coconut_tail_call_of(_combined)("connect", connect, x, y)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def fromGraph(g: _G.Graph[T.Any]) -> T.Any:  #76 (line in Coconut source)
    """An expression as a graph of any type, which is how all of the functions here are defined."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("graph", lambda example: _G.foldg(_empty_at(example), _coconut_complex_partial(_vertex_at, {1: example}, 2, ()), overlay, connect, g))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGraph)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def edge(x: T.Any, y: T.Any) -> T.Any:  #81 (line in Coconut source)
    """edge :: Graph g => Vertex g -> Vertex g -> g"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.edge(x, y))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #86 (line in Coconut source)
    """vertices :: Graph g => [Vertex g] -> g"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.vertices(xs))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #91 (line in Coconut source)
    """edges :: Graph g => [(Vertex g, Vertex g)] -> g"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.edges(xs))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #91 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #96 (line in Coconut source)
    """overlays :: Graph g => [g] -> g"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_folded)(overlay, graphs)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #101 (line in Coconut source)
    """connects :: Graph g => [g] -> g"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(_folded)(connect, graphs)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #101 (line in Coconut source)


def _folded(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], graphs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #106 (line in Coconut source)
    *others, last = list(graphs) or [empty,]  #107 (line in Coconut source)
    return reduce(lambda below, g: op(g, below), reversed(others), last)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #106 (line in Coconut source)


def isSubgraphOf(x: T.Any, y: T.Any) -> bool:  #111 (line in Coconut source)
    """isSubgraphOf :: (Graph g, Eq g) => g -> g -> Bool"""  #112 (line in Coconut source)
    return overlay(x, y) == y  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #116 (line in Coconut source)
    """path :: Graph g => [Vertex g] -> g"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.path(xs))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #121 (line in Coconut source)
    """circuit :: Graph g => [Vertex g] -> g"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.circuit(xs))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #126 (line in Coconut source)
    """clique :: Graph g => [Vertex g] -> g"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.clique(xs))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #131 (line in Coconut source)
    """biclique :: Graph g => [Vertex g] -> [Vertex g] -> g"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.biclique(xs, ys))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #131 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def star(x: T.Any, ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #136 (line in Coconut source)
    """star :: Graph g => Vertex g -> [Vertex g] -> g"""  #137 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.star(x, ys))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #136 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def tree(t: Node[T.Any]) -> T.Any:  #141 (line in Coconut source)
    """tree :: Graph g => Tree (Vertex g) -> g"""  #142 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.tree(t))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #141 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[T.Any]]) -> T.Any:  #146 (line in Coconut source)
    """forest :: Graph g => Forest (Vertex g) -> g"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(fromGraph)(_G.forest(trees))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #146 (line in Coconut source)


__all__ = [  #151 (line in Coconut source)
    "empty",  #152 (line in Coconut source)
    "vertex",  #153 (line in Coconut source)
    "overlay",  #154 (line in Coconut source)
    "connect",  #155 (line in Coconut source)
    "fromGraph",  #156 (line in Coconut source)
    "edge",  #157 (line in Coconut source)
    "vertices",  #158 (line in Coconut source)
    "edges",  #159 (line in Coconut source)
    "overlays",  #160 (line in Coconut source)
    "connects",  #161 (line in Coconut source)
    "isSubgraphOf",  #162 (line in Coconut source)
    "path",  #163 (line in Coconut source)
    "circuit",  #164 (line in Coconut source)
    "clique",  #165 (line in Coconut source)
    "biclique",  #166 (line in Coconut source)
    "star",  #167 (line in Coconut source)
    "tree",  #168 (line in Coconut source)
    "forest"]  #169 (line in Coconut source)
