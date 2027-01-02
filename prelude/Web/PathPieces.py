#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafec0ece

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Web/PathPieces.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.PathPieces (the path-pieces package): types whose values can be a piece of
a URL's path.

    toPathPiece(42)              # '42'
    fromPathPiece(int, "42")     # Just(42)
    fromPathPiece(int, "fish")   # Nothing()

As with other classes that read things, the type comes first. Types of your own
define __toPathPiece__(self) and a static __fromPathPiece__(s).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.instances import noInstance  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #21 (line in Coconut source)
from prelude.Text.Read import readMaybe  #22 (line in Coconut source)
from prelude.typevars import TypeForm  #23 (line in Coconut source)
from prelude.util import type_parts  #24 (line in Coconut source)
from prelude.util import unalias  #24 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def toPathPiece(x: T.Any) -> str:  #27 (line in Coconut source)
        """
    toPathPiece :: PathPiece s => s -> Text
    -- overridden by the __toPathPiece__ method
    """  #27 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_x_0 = x  #33 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toPathPiece__"):  #33 (line in Coconut source)
            return method(_coconut_case_x_0, "__toPathPiece__")()  #33 (line in Coconut source)
        if _coconut.isinstance(x, str):  #34 (line in Coconut source)
            s = _coconut_sentinel  #34 (line in Coconut source)
            return s  #34 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #35 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0:  #35 (line in Coconut source)
            return "_"  #35 (line in Coconut source)
        _coconut_case_item_0 = x  #36 (line in Coconut source)
        if _coconut.bool():  #36 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #36 (line in Coconut source)
            return show(_coconut_case_x_1)  #36 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #37 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #37 (line in Coconut source)
            return "Just " + toPathPiece(_coconut_case_x_2)  #37 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #38 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #38 (line in Coconut source)
            return "Nothing"  #38 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #39 (line in Coconut source)
        return noInstance("PathPiece", _coconut_case_x_3)  #39 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #27 (line in Coconut source)
    def toPathPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """
    toPathPiece :: PathPiece s => s -> Text
    -- overridden by the __toPathPiece__ method
    """  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if (defines)(x, "__toPathPiece__"):  #33 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toPathPiece__"))()  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #34 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #34 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                s = _coconut_match_set_name_s  #34 (line in Coconut source)

                return s  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #35 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

                return "_"  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, Day)):  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return _coconut_tail_call_of(show)(x)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return "Just " + toPathPiece(x)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #38 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)

                return "Nothing"  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("PathPiece", x)  #39 (line in Coconut source)



        if not _coconut_match_check_0:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPathPiece', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #27 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def fromPathPiece(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Maybe[_coconut_typevar_A_0]:  #42 (line in Coconut source)
    """
    fromPathPiece :: PathPiece s => Text -> Maybe s
    -- overridden by the static __fromPathPiece__ method, which also gets a
    --  generic type's arguments
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_from_piece)(unalias(tp), s)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPathPiece)  #42 (line in Coconut source)


_integer = _re.compile(r"[+-]?[0-9]+", _re.ASCII)  #51 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _from_piece(tp: T.Any, s: str) -> Maybe[T.Any]:  #54 (line in Coconut source)

        _coconut_case_tp_0 = tp  #56 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_0)[0], "__fromPathPiece__"):  #56 (line in Coconut source)
            _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_case_tp_0)  #58 (line in Coconut source)
            return method(_coconut_where_origin_0, "__fromPathPiece__")(s, *_coconut_where_args_0)  #57 (line in Coconut source)

        _coconut_case_item_1 = tp  #59 (line in Coconut source)
        if _coconut.bool():  #59 (line in Coconut source)
            return Just(s)  #59 (line in Coconut source)
        _coconut_case_item_2 = tp  #60 (line in Coconut source)
        if _coconut.bool():  #60 (line in Coconut source)
            return Just(int(s)) if _integer.fullmatch(s) else nothing  #60 (line in Coconut source)
        _coconut_case_item_3 = tp  #61 (line in Coconut source)
        if _coconut.bool():  #61 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #61 (line in Coconut source)
            return readMaybe(s, _coconut_case_tp_1)  #61 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_case_match_to_0 = type_parts(_coconut_case_tp_2)  #63 (line in Coconut source)
        _coconut_match_iterators_0 = _coconut_match_iterators()  #64 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if not TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #64 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #64 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == tuple):  #64 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #64 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #64 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #64 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #64 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==tuple, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return Just(()) if s == "_" else nothing  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #65 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #65 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[1]  #65 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0)):  #65 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_10), _coconut_match_temp_10)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #65 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_11) >= 1:  #65 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_case_match_check_0 and not (s == "Nothing"):  #65 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #65 (line in Coconut source)

                if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #65 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #65 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, (_, *_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    assert s == "Nothing"  #65 (line in Coconut source)
                return Just(nothing)  #65 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #66 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut.unmatched  #66 (line in Coconut source)
                inside = _coconut.unmatched  #66 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_0[1]  #66 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_12) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0)):  #66 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_12), _coconut_match_temp_12)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_12) is not _coconut.list else _coconut_match_temp_12  #66 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_13) >= 1:  #66 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_13[0]  #66 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_0:  #66 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #66 (line in Coconut source)
            if _coconut_case_match_check_0 and not (s.startswith("Just ")):  #66 (line in Coconut source)
                _coconut_case_match_check_0 = False  #66 (line in Coconut source)

            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #66 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types))):  #66 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, (inside, *_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    assert s.startswith("Just ")  #66 (line in Coconut source)
                return (fromPathPiece(inside, s[len("Just "):]).__fmap__(Just))  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #69 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #69 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
                return nothing  #69 (line in Coconut source)
        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #70 (line in Coconut source)
        return noInstance("PathPiece", _coconut_case_tp_2)  #70 (line in Coconut source)


# Any number of pieces:


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"tp": 'T.Any', "s": 'str', "return": 'Maybe[T.Any]'})  #54 (line in Coconut source)
    def _from_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #56 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #56 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_14  #56 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_15  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #56 (line in Coconut source)
                s = _coconut_match_set_name_s  #56 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__fromPathPiece__"):  #56 (line in Coconut source)

                    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #58 (line in Coconut source)
                    return _coconut_tail_call_of(method(_coconut_where_origin_0, "__fromPathPiece__"))(s, *_coconut_where_args_0)  #57 (line in Coconut source)

                else:  #56 (line in Coconut source)
                    _coconut_match_check_1 = False  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #59 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_17  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                _coconut_match_check_1 = False  #59 (line in Coconut source)
                if not _coconut_match_check_1:  #59 (line in Coconut source)
                    if _coconut_match_temp_16 == str:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)

                if not _coconut_match_check_1:  #59 (line in Coconut source)
                    if _coconut_match_temp_16 == T.Any:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)

            if _coconut_match_check_1:  #59 (line in Coconut source)
                s = _coconut_match_set_name_s  #59 (line in Coconut source)

                return _coconut_tail_call_of(Just)(s)  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                if _coconut_match_args[0] == int:  #60 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #60 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                s = _coconut_match_set_name_s  #60 (line in Coconut source)

                if _integer.fullmatch(s):  #60 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(int(s))  #60 (line in Coconut source)
                return nothing  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #61 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #61 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #61 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                _coconut_match_check_1 = False  #61 (line in Coconut source)
                if not _coconut_match_check_1:  #61 (line in Coconut source)
                    if _coconut_match_temp_19 == bool:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)

                if not _coconut_match_check_1:  #61 (line in Coconut source)
                    if _coconut_match_temp_19 == Day:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)

            if _coconut_match_check_1:  #61 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #61 (line in Coconut source)
                s = _coconut_match_set_name_s  #61 (line in Coconut source)

                return _coconut_tail_call_of(readMaybe)(s, tp)  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #62 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #62 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #62 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_22  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #62 (line in Coconut source)
                s = _coconut_match_set_name_s  #62 (line in Coconut source)

                _coconut_case_match_to_0 = type_parts(tp)  #63 (line in Coconut source)
                _coconut_match_iterators_0 = _coconut_match_iterators()  #64 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
                if not TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #64 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #64 (line in Coconut source)
                    if TYPE_CHECKING:  #64 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #64 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == tuple):  #64 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #64 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #64 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #64 (line in Coconut source)
                    if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #64 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #64 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #64 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==tuple, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
                    if s == "_":  #64 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(())  #64 (line in Coconut source)
                    return nothing  #64 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #65 (line in Coconut source)
                        if TYPE_CHECKING:  #65 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #65 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #65 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0[1]  #65 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0)):  #65 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_10), _coconut_match_temp_10)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #65 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_11) >= 1:  #65 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #65 (line in Coconut source)
                        if _coconut_case_match_check_0 and not (s == "Nothing"):  #65 (line in Coconut source)
                            _coconut_case_match_check_0 = False  #65 (line in Coconut source)

                        if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #65 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #65 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #65 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, (_, *_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
                        if TYPE_CHECKING:  #65 (line in Coconut source)
                            assert s == "Nothing"  #65 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(nothing)  #65 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
                    if TYPE_CHECKING:  #66 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #66 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut.unmatched  #66 (line in Coconut source)
                        inside = _coconut.unmatched  #66 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #66 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_case_match_to_0[1]  #66 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_12) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0)):  #66 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_12), _coconut_match_temp_12)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_12) is not _coconut.list else _coconut_match_temp_12  #66 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) >= 1:  #66 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_13[0]  #66 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
                    if _coconut_case_match_check_0:  #66 (line in Coconut source)
                        inside = _coconut_match_set_name_inside  #66 (line in Coconut source)
                    if _coconut_case_match_check_0 and not (s.startswith("Just ")):  #66 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #66 (line in Coconut source)

                    if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #66 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #66 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types))):  #66 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, (inside, *_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
                        if TYPE_CHECKING:  #66 (line in Coconut source)
                            assert s.startswith("Just ")  #66 (line in Coconut source)
                        return _coconut_tail_call_of(fromPathPiece(inside, s[len("Just "):]).__fmap__)(Just)  #67 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
                    if TYPE_CHECKING:  #69 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #69 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == Maybe):  #69 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #69 (line in Coconut source)
                    if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #69 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #69 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (==Maybe, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
                        return nothing  #69 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #70 (line in Coconut source)
                return _coconut_tail_call_of(noInstance)("PathPiece", tp)  #70 (line in Coconut source)






        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_piece', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def toPathMultiPiece(xs: T.Any) -> _coconut.typing.Sequence[str]:  #76 (line in Coconut source)
        """
    toPathMultiPiece :: PathMultiPiece s => s -> [Text]
    -- overridden by the __toPathMultiPiece__ method
    """  #76 (line in Coconut source)

        _coconut_case_xs_0 = xs  #82 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__toPathMultiPiece__"):  #82 (line in Coconut source)
            return method(_coconut_case_xs_0, "__toPathMultiPiece__")()  #83 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #84 (line in Coconut source)
        return [toPathPiece(x) for x in _coconut_case_xs_1]  #84 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": '_coconut.typing.Sequence[str]'})  #76 (line in Coconut source)
    def toPathMultiPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    toPathMultiPiece :: PathMultiPiece s => s -> [Text]
    -- overridden by the __toPathMultiPiece__ method
    """  #76 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_2:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #82 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_23  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_2 = True  #82 (line in Coconut source)
            if _coconut_match_check_2:  #82 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #82 (line in Coconut source)
                if (defines)(xs, "__toPathMultiPiece__"):  #82 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__toPathMultiPiece__"))()  #83 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_2 = False  #82 (line in Coconut source)

        if not _coconut_match_check_2:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #84 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_24  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #84 (line in Coconut source)

                return [toPathPiece(x) for x in xs]  #84 (line in Coconut source)



        if _coconut_match_check_2 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPathMultiPiece', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def fromPathMultiPiece(tp: TypeForm[_coconut_typevar_A_1], pieces: _coconut.typing.Sequence[str]) -> Maybe[_coconut_typevar_A_1]:  #87 (line in Coconut source)
    """
    fromPathMultiPiece :: PathMultiPiece s => [Text] -> Maybe s
    -- overridden by the static __fromPathMultiPiece__ method
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_from_pieces)(unalias(tp), pieces)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPathMultiPiece)  #87 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def _from_pieces(tp: T.Any, pieces: _coconut.typing.Sequence[str]) -> Maybe[T.Any]:  #95 (line in Coconut source)

        _coconut_case_tp_3 = tp  #97 (line in Coconut source)
        if (defines)(_coconut_case_tp_3, "__fromPathMultiPiece__"):  #97 (line in Coconut source)
            return method(_coconut_case_tp_3, "__fromPathMultiPiece__")(pieces)  #98 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #99 (line in Coconut source)
        _coconut_where___0, _coconut_where_args_1 = type_parts(_coconut_case_tp_4)  #102 (line in Coconut source)
        _coconut_where_inside_0 = _coconut_where_args_1[0] if _coconut_where_args_1 else str  #103 (line in Coconut source)


        return (  #99 (line in Coconut source)
            (asTypeOf)(mapM(_coconut_partial(fromPathPiece, _coconut_where_inside_0), list(pieces)), nothing))  #100 (line in Coconut source)

else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('0 tp, pieces', {"tp": 'T.Any', "pieces": '_coconut.typing.Sequence[str]', "return": 'Maybe[T.Any]'})  #95 (line in Coconut source)
    def _from_pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_3:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pieces" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #97 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pieces")  #97 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_25  #97 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut_match_temp_26  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_3 = True  #97 (line in Coconut source)
            if _coconut_match_check_3:  #97 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #97 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #97 (line in Coconut source)
                if (defines)(tp, "__fromPathMultiPiece__"):  #97 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__fromPathMultiPiece__"))(pieces)  #98 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_3 = False  #97 (line in Coconut source)

        if not _coconut_match_check_3:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pieces" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #99 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pieces")  #99 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_27  #99 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut_match_temp_28  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_3 = True  #99 (line in Coconut source)
            if _coconut_match_check_3:  #99 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #99 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #99 (line in Coconut source)

                _coconut_where___0, _coconut_where_args_1 = type_parts(tp)  #102 (line in Coconut source)
                _coconut_where_inside_0 = _coconut_where_args_1[0] if _coconut_where_args_1 else str  #103 (line in Coconut source)


                return _coconut_tail_call_of((asTypeOf))(mapM(_coconut_partial(fromPathPiece, _coconut_where_inside_0), list(pieces)), nothing)  #100 (line in Coconut source)


        if _coconut_match_check_3 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_pieces', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def readFromPathPiece(tp: TypeForm[_coconut_typevar_A_2], s: str) -> Maybe[_coconut_typevar_A_2]:  #106 (line in Coconut source)
    """
    readFromPathPiece :: Read s => Text -> Maybe s
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(readMaybe)(s, tp)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFromPathPiece)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def showToPathPiece(x: T.Any) -> str:  #113 (line in Coconut source)
    """
    showToPathPiece :: Show s => s -> Text
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showToPathPiece)  #113 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "toPathPiece",  #121 (line in Coconut source)
    "fromPathPiece",  #122 (line in Coconut source)
    "toPathMultiPiece",  #123 (line in Coconut source)
    "fromPathMultiPiece",  #124 (line in Coconut source)
    "readFromPathPiece",  #125 (line in Coconut source)
    "showToPathPiece"]  #126 (line in Coconut source)
