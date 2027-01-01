#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2745c3e9

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Formatting/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting.Combinators: formats made from other formats.

    format(took(3, commaSpaceSep(ords)), count(1)) == "1st, 2nd, 3rd"
    format(uppercased(text % "!"), "stop") == "STOP!"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.foldable import toList  #10 (line in Coconut source)
from prelude.base.num import ceiling  #11 (line in Coconut source)
from prelude.base.num import floor  #11 (line in Coconut source)
from prelude.base.num import truncate  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.Control.Lens import view  #13 (line in Coconut source)
from prelude.Formatting.Formatters import bin  #14 (line in Coconut source)
from prelude.Formatting.Formatters import hex  #14 (line in Coconut source)
from prelude.Formatting.Formatters import oct  #14 (line in Coconut source)
from prelude.Formatting.Formatters import builder  #14 (line in Coconut source)
from prelude.Formatting.Formatters import fconst  #14 (line in Coconut source)
from prelude.Formatting.Internal import AsFormat  #15 (line in Coconut source)
from prelude.Formatting.Internal import Format  #15 (line in Coconut source)
from prelude.Formatting.Internal import format  #15 (line in Coconut source)
from prelude.Formatting.Internal import later  #15 (line in Coconut source)
from prelude.Formatting.Internal import mapf  #15 (line in Coconut source)
from prelude.Formatting.Internal import now  #15 (line in Coconut source)
from prelude.Formatting.Internal import _coconut_op_U25_U2e  #16 (line in Coconut source)
import prelude.Data.Text as Text  #17 (line in Coconut source)


_to_list = list  #20 (line in Coconut source)


# Values that might not be there:


@_coconut_tco  #26 (line in Coconut source)
def maybed(default: str, fmt: Format) -> Format:  #26 (line in Coconut source)
    """
    maybed :: Builder -> Format Builder (a -> Builder) -> Format r (Maybe a -> r)
    """  #29 (line in Coconut source)

    if TYPE_CHECKING:  #31 (line in Coconut source)
        @_coconut_tco  #31 (line in Coconut source)
        def written(x: Maybe[T.Any]) -> str:  #31 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #31 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #31 (line in Coconut source)
                    pass  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #31 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #33 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #33 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #33 (line in Coconut source)
                return default  #33 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #34 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #34 (line in Coconut source)
                return format(fmt, _coconut_case_x_0)  #34 (line in Coconut source)

            raise _coconut.NotImplementedError  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        @_coconut_tco  #31 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'str'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "str": lambda: str})  #31 (line in Coconut source)
        def written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
            if not _coconut_match_check_0:  #33 (line in Coconut source)
                if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #33 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #33 (line in Coconut source)
                            _coconut_match_check_0 = None  #33 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)

                    return default  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #34 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #34 (line in Coconut source)
                            _coconut_match_check_0 = None  #34 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  #34 (line in Coconut source)

                    return _coconut_tail_call_of(format)(fmt, x)  #34 (line in Coconut source)


            if not _coconut_match_check_0:  #31 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def written', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #31 (line in Coconut source)




    return _coconut_tail_call_of(later)(written)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybed)  #26 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def optioned(fmt: Format) -> Format:  #39 (line in Coconut source)
    """
    optioned :: Format Builder (a -> Builder) -> Format r (Maybe a -> r)
    -- with nothing for Nothing
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(maybed)("", fmt)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optioned)  #39 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def eithered(left: Format, right: Format) -> Format:  #47 (line in Coconut source)
    """
    eithered :: Format Builder (a -> Builder) -> Format Builder (b -> Builder) -> Format r (Either a b -> r)
    """  #50 (line in Coconut source)

    if TYPE_CHECKING:  #52 (line in Coconut source)
        @_coconut_tco  #52 (line in Coconut source)
        def written(x: Either[T.Any, T.Any]) -> str:  #52 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #52 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #52 (line in Coconut source)
                    pass  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #52 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
            if _coconut.isinstance(x, Left):  #54 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #54 (line in Coconut source)
                return format(left, _coconut_case_x_1)  #54 (line in Coconut source)
            if _coconut.isinstance(x, Right):  #55 (line in Coconut source)
                _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #55 (line in Coconut source)
                return format(right, _coconut_case_x_2)  #55 (line in Coconut source)

            raise _coconut.NotImplementedError  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        @_coconut_tco  #52 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Either[T.Any, T.Any]', "return": 'str'}, closure={"Either": lambda: Either, "T": lambda: T, "str": lambda: str})  #52 (line in Coconut source)
        def written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if not _coconut_match_check_1:  #54 (line in Coconut source)
                if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #54 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_1 = True  #54 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #54 (line in Coconut source)
                            _coconut_match_check_1 = None  #54 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #54 (line in Coconut source)
                if _coconut_match_check_1:  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)

                    return _coconut_tail_call_of(format)(left, x)  #54 (line in Coconut source)

            if not _coconut_match_check_1:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #55 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #55 (line in Coconut source)
                            _coconut_match_check_1 = None  #55 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)

                    return _coconut_tail_call_of(format)(right, x)  #55 (line in Coconut source)


            if not _coconut_match_check_1:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def written', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #52 (line in Coconut source)




    return _coconut_tail_call_of(later)(written)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eithered)  #47 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def lefted(fmt: Format) -> Format:  #60 (line in Coconut source)
    """lefted :: Format Builder (a -> Builder) -> Format r (Either a x -> r)"""  #61 (line in Coconut source)
    return _coconut_tail_call_of(eithered)(fmt, fconst(""))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lefted)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def righted(fmt: Format) -> Format:  #65 (line in Coconut source)
    """righted :: Format Builder (a -> Builder) -> Format r (Either x a -> r)"""  #66 (line in Coconut source)
    return _coconut_tail_call_of(eithered)(fconst(""), fmt)  #67 (line in Coconut source)


# Structures of values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(righted)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _elements(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #73 (line in Coconut source)
    """The elements of a Foldable (including iterators, which might not end)."""  #74 (line in Coconut source)
    if (isinstance)(xs, T.Iterator):  #75 (line in Coconut source)
        return xs  #75 (line in Coconut source)
    return _coconut_tail_call_of(toList)(xs)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def concatenated(fmt: Format) -> Format:  #78 (line in Coconut source)
    """concatenated :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(joinedWith)("".join, fmt)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatenated)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def joinedWith(joiner: _coconut.typing.Callable[[T.List[str]], str], fmt: Format) -> Format:  #83 (line in Coconut source)
    """
    joinedWith :: Foldable t => ([Text] -> Text) -> Format Builder (a -> Builder) -> Format r (t a -> r)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_base_compose(_elements, (_coconut_builtin_partial(map, _coconut_partial(format, fmt)), 0, False), (_to_list, 0, False), (joiner, 0, False)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinedWith)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def intercalated(separator: str, fmt: Format) -> Format:  #90 (line in Coconut source)
    """intercalated :: Foldable t => Text -> Format Builder (a -> Builder) -> Format r (t a -> r)"""  #91 (line in Coconut source)
    return _coconut_tail_call_of(joinedWith)(separator.join, fmt)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalated)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def unworded(fmt: Format) -> Format:  #95 (line in Coconut source)
    """unworded :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(joinedWith)(Text.unwords, fmt)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unworded)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def unlined(fmt: Format) -> Format:  #100 (line in Coconut source)
    """
    unlined :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)
    -- with a newline after each one
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(joinedWith)(Text.unlines, fmt)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlined)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def spaced(fmt: Format) -> Format:  #108 (line in Coconut source)
    """spaced :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)"""  #109 (line in Coconut source)
    return _coconut_tail_call_of(intercalated)(" ", fmt)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaced)  #108 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def commaSep(fmt: Format) -> Format:  #113 (line in Coconut source)
    """commaSep :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(intercalated)(",", fmt)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSep)  #113 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def commaSpaceSep(fmt: Format) -> Format:  #118 (line in Coconut source)
    """commaSpaceSep :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)"""  #119 (line in Coconut source)
    return _coconut_tail_call_of(intercalated)(", ", fmt)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSpaceSep)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def took(n: int, fmt: Format) -> Format:  #123 (line in Coconut source)
    """
    took :: Int -> Format r ([a] -> r) -> Format r ([a] -> r)
    -- only the first ones
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(mapf)(_coconut_partial(_coconut_iter_getitem, index=(_coconut.slice(None, n))), fmt)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(took)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def dropped(n: int, fmt: Format) -> Format:  #131 (line in Coconut source)
    """
    dropped :: Int -> Format r ([a] -> r) -> Format r ([a] -> r)
    -- all but the first ones
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(mapf)(_coconut_partial(_coconut_iter_getitem, index=(_coconut.slice(n, None))), fmt)  #136 (line in Coconut source)


# Splitting what a format wrote, and writing the pieces:


#: something that makes a format of a list from a format of its elements, such
#: as commaSep
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropped)  #131 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    ListFormat = _coconut.TypeAliasType("ListFormat", '_coconut.typing.Callable[[Format], Format]')  # type: _coconut.typing.TypeAlias  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    ListFormat = _coconut_type_alias('ListFormat', '_coconut.typing.Callable[[Format], Format]', _coconut.globals())  #144 (line in Coconut source)



@_coconut_tco  #147 (line in Coconut source)
def splatWith(splitter: _coconut.typing.Callable[[str], T.List[str]], among: ListFormat, fmt: Format) -> Format:  #147 (line in Coconut source)
    """
    splatWith :: (Text -> [Text]) -> (Format r' (Builder -> r') -> Format Builder ([Builder] -> Builder)) ->
        Format r a -> Format r a
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U25_U2e))(mapf(splitter, among(builder)), fmt)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splatWith)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def splat(p: _coconut.typing.Callable[[str], bool], among: ListFormat, fmt: Format) -> Format:  #155 (line in Coconut source)
    """
    splat :: (Char -> Bool) -> (Format r' (Builder -> r') -> Format Builder ([Builder] -> Builder)) ->
        Format r a -> Format r a
    -- at the characters that satisfy the predicate
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(splatWith)(_coconut_partial(Text.split, p), among, fmt)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splat)  #155 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def splatOn(separator: str, among: ListFormat, fmt: Format) -> Format:  #164 (line in Coconut source)
    """
    splatOn :: Text -> (Format r' (Builder -> r') -> Format Builder ([Builder] -> Builder)) ->
        Format r a -> Format r a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(splatWith)(_coconut_partial(Text.splitOn, separator), among, fmt)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splatOn)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def worded(among: ListFormat, fmt: Format) -> Format:  #172 (line in Coconut source)
    """
    worded :: (Format r' (Builder -> r') -> Format Builder ([Builder] -> Builder)) -> Format r a -> Format r a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(splatWith)(Text.words, among, fmt)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(worded)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def lined(among: ListFormat, fmt: Format) -> Format:  #179 (line in Coconut source)
    """
    lined :: (Format r' (Builder -> r') -> Format Builder ([Builder] -> Builder)) -> Format r a -> Format r a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(splatWith)(Text.lines, among, fmt)  #183 (line in Coconut source)


# Changing what a format wrote:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lined)  #179 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def alteredWith(func: _coconut.typing.Callable[[str], str], fmt: Format) -> Format:  #189 (line in Coconut source)
    """alteredWith :: (Text -> Text) -> Format r a -> Format r a"""  #190 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U25_U2e))(later(func), fmt)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alteredWith)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def charsKeptIf(p: _coconut.typing.Callable[[str], bool], fmt: Format) -> Format:  #194 (line in Coconut source)
    """charsKeptIf :: (Char -> Bool) -> Format r a -> Format r a"""  #195 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(_coconut_base_compose(_coconut_builtin_partial(filter, p), ("".join, 0, False)), fmt)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charsKeptIf)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def charsRemovedIf(p: _coconut.typing.Callable[[str], bool], fmt: Format) -> Format:  #199 (line in Coconut source)
    """charsRemovedIf :: (Char -> Bool) -> Format r a -> Format r a"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(charsKeptIf)(_coconut_base_compose(p, ((_coconut.operator.not_), 0, False)), fmt)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charsRemovedIf)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def replaced(needle: str, replacement: str, fmt: Format) -> Format:  #204 (line in Coconut source)
    """replaced :: Text -> Text -> Format r a -> Format r a"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(_coconut.operator.methodcaller("replace", needle, replacement), fmt)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaced)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def uppercased(fmt: Format) -> Format:  #209 (line in Coconut source)
    """uppercased :: Format r a -> Format r a"""  #210 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), fmt)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uppercased)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def lowercased(fmt: Format) -> Format:  #214 (line in Coconut source)
    """lowercased :: Format r a -> Format r a"""  #215 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), fmt)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowercased)  #214 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def titlecased(fmt: Format) -> Format:  #219 (line in Coconut source)
    """titlecased :: Format r a -> Format r a"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(Text.toTitle, fmt)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(titlecased)  #219 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def ltruncated(n: int, fmt: Format) -> Format:  #224 (line in Coconut source)
    """
    ltruncated :: Int64 -> Format r a -> Format r a
    -- keeps the left of what's too long, with ... at the end
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(ctruncated)(n - 3, 0, fmt)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ltruncated)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def rtruncated(n: int, fmt: Format) -> Format:  #232 (line in Coconut source)
    """
    rtruncated :: Int64 -> Format r a -> Format r a
    -- keeps the right of what's too long, with ... at the start
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(ctruncated)(0, n - 3, fmt)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rtruncated)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def ctruncated(start: int, end: int, fmt: Format) -> Format:  #240 (line in Coconut source)
    """
    ctruncated :: Int64 -> Int64 -> Format r a -> Format r a
    -- keeps that many characters at the start and at the end, with ... between
    """  #244 (line in Coconut source)
    def _coconut_where_shorten_0(t: str) -> str:  #245 (line in Coconut source)
        return (t  #247 (line in Coconut source)
            if len(t) <= start + end + 3  #248 (line in Coconut source)
            else Text.take(start, t) + "..." + Text.takeEnd(end, t))  #249 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_shorten_0, None, lambda: {"str": lambda: str})  #246 (line in Coconut source)


    return _coconut_tail_call_of(alteredWith)(_coconut_where_shorten_0, fmt)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ctruncated)  #240 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def lpadded(width: int, pad: str, fmt: Format) -> Format:  #253 (line in Coconut source)
    """
    lpadded :: Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)
    -- padded at its left
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(_coconut_partial(Text.justifyRight, width, pad), fmt)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpadded)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def rpadded(width: int, pad: str, fmt: Format) -> Format:  #261 (line in Coconut source)
    """
    rpadded :: Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)
    -- padded at its right
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(_coconut_partial(Text.justifyLeft, width, pad), fmt)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpadded)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def cpadded(width: int, pad: str, fmt: Format) -> Format:  #269 (line in Coconut source)
    """cpadded :: Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)"""  #270 (line in Coconut source)
    return _coconut_tail_call_of(alteredWith)(_coconut_partial(Text.center, width, pad), fmt)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cpadded)  #269 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def lfixed(width: int, pad: str, fmt: Format) -> Format:  #274 (line in Coconut source)
    """
    lfixed :: Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)
    -- always the same width, at its left
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(ltruncated)(width, rpadded(width, pad, fmt))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfixed)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def rfixed(width: int, pad: str, fmt: Format) -> Format:  #282 (line in Coconut source)
    """rfixed :: Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)"""  #283 (line in Coconut source)
    return _coconut_tail_call_of(rtruncated)(width, lpadded(width, pad, fmt))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rfixed)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def cfixed(start: int, end: int, pad: str, fmt: Format) -> Format:  #287 (line in Coconut source)
    """cfixed :: Int64 -> Int64 -> Char -> Format r (a -> r) -> Format r (a -> r)"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(ctruncated)(start, end, cpadded(start + end + 3, pad, fmt))  #289 (line in Coconut source)


# Around what a format writes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfixed)  #287 (line in Coconut source)


def prefixed(before: str, fmt: AsFormat) -> Format:  #295 (line in Coconut source)
    """prefixed :: Builder -> Format r a -> Format r a"""  #296 (line in Coconut source)
    return now(before) % fmt  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixed)  #295 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def suffixed(after: str, fmt: AsFormat) -> Format:  #300 (line in Coconut source)
    """suffixed :: Builder -> Format r a -> Format r a"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(enclosed)("", after, fmt)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffixed)  #300 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def surrounded(around: str, fmt: AsFormat) -> Format:  #305 (line in Coconut source)
    """surrounded :: Builder -> Format r a -> Format r a"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(enclosed)(around, around, fmt)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surrounded)  #305 (line in Coconut source)


def enclosed(before: str, after: str, fmt: AsFormat) -> Format:  #310 (line in Coconut source)
    """enclosed :: Builder -> Builder -> Format r a -> Format r a"""  #311 (line in Coconut source)
    return now(before) % fmt % after  #312 (line in Coconut source)


#: squoted :: Format r a -> Format r a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclosed)  #310 (line in Coconut source)


squoted = _coconut_partial(surrounded, "'")  #316 (line in Coconut source)

#: dquoted :: Format r a -> Format r a
dquoted = _coconut_partial(surrounded, '"')  #319 (line in Coconut source)

#: parenthesised :: Format r a -> Format r a
parenthesised = _coconut_partial(enclosed, "(", ")")  #322 (line in Coconut source)

#: squared :: Format r a -> Format r a
squared = _coconut_partial(enclosed, "[", "]")  #325 (line in Coconut source)

#: braced :: Format r a -> Format r a
braced = _coconut_partial(enclosed, "{", "}")  #328 (line in Coconut source)

#: angled :: Format r a -> Format r a
angled = _coconut_partial(enclosed, "<", ">")  #331 (line in Coconut source)

#: backticked :: Format r a -> Format r a
backticked = _coconut_partial(surrounded, "`")  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def indented(n: int, fmt: AsFormat) -> Format:  #337 (line in Coconut source)
    """indented :: Int -> Format r a -> Format r a"""  #338 (line in Coconut source)
    return _coconut_tail_call_of(prefixed)(" " * n, fmt)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indented)  #337 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def indentedLines(n: int, fmt: Format) -> Format:  #342 (line in Coconut source)
    """indentedLines :: Foldable t => Int -> Format Builder (a -> Builder) -> Format r (t a -> r)"""  #343 (line in Coconut source)
    return _coconut_tail_call_of(unlined)(indented(n, fmt))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indentedLines)  #342 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def reindented(n: int, fmt: Format) -> Format:  #347 (line in Coconut source)
    """
    reindented :: Int -> Format r a -> Format r a
    -- every line that a format writes
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(lined)(_coconut_partial(indentedLines, n), fmt)  #352 (line in Coconut source)


# Changing the argument:


#: roundedTo :: (Integral i, RealFrac d, Functor f) => f (i -> r) -> f (d -> r)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reindented)  #347 (line in Coconut source)


roundedTo = _coconut_partial(mapf, round)  #359 (line in Coconut source)

#: truncatedTo :: (Integral i, RealFrac d, Functor f) => f (i -> r) -> f (d -> r)
truncatedTo = _coconut_partial(mapf, truncate)  #362 (line in Coconut source)

#: ceilingedTo :: (Integral i, RealFrac d, Functor f) => f (i -> r) -> f (d -> r)
ceilingedTo = _coconut_partial(mapf, ceiling)  #365 (line in Coconut source)

#: flooredTo :: (Integral i, RealFrac d, Functor f) => f (i -> r) -> f (d -> r)
flooredTo = _coconut_partial(mapf, floor)  #368 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def viewed(optic: T.Any, fmt: Format) -> Format:  #371 (line in Coconut source)
    """
    viewed :: ((a -> Const a b) -> s -> Const a t) -> Format r (a -> r) -> Format r (s -> r)
    -- what a lens finds in the argument
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(mapf)(_coconut_partial(view, optic), fmt)  #376 (line in Coconut source)


#: accessed :: (s -> a) -> Format r (a -> r) -> Format r (s -> r)
#: -- what a function makes of the argument, such as one of its fields:
#: --  accessed(.name, text)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewed)  #371 (line in Coconut source)


accessed = mapf  #382 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def binPrefix(n: int) -> Format:  #385 (line in Coconut source)
    """binPrefix :: Integral a => Int64 -> Format r (a -> r)"""  #386 (line in Coconut source)
    return _coconut_tail_call_of(prefixed)("0b", lpadded(n, "0", bin))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binPrefix)  #385 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def octPrefix(n: int) -> Format:  #390 (line in Coconut source)
    """octPrefix :: Integral a => Int64 -> Format r (a -> r)"""  #391 (line in Coconut source)
    return _coconut_tail_call_of(prefixed)("0o", lpadded(n, "0", oct))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(octPrefix)  #390 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def hexPrefix(n: int) -> Format:  #395 (line in Coconut source)
    """hexPrefix :: Integral a => Int64 -> Format r (a -> r)"""  #396 (line in Coconut source)
    return _coconut_tail_call_of(prefixed)("0x", lpadded(n, "0", hex))  #397 (line in Coconut source)


# (named last, since the module needs Python's list too)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexPrefix)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def list(fmt: Format) -> Format:  #403 (line in Coconut source)
    """
    list :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)
    -- like [one, two, three]
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(squared)(commaSpaceSep(fmt))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #403 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def qlist(fmt: Format) -> Format:  #411 (line in Coconut source)
    """
    qlist :: Foldable t => Format Builder (a -> Builder) -> Format r (t a -> r)
    -- like ["one", "two", "three"]
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(squared)(commaSpaceSep(dquoted(fmt)))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qlist)  #411 (line in Coconut source)


__all__ = [  #419 (line in Coconut source)
    "maybed",  #420 (line in Coconut source)
    "optioned",  #421 (line in Coconut source)
    "eithered",  #422 (line in Coconut source)
    "lefted",  #423 (line in Coconut source)
    "righted",  #424 (line in Coconut source)
    "concatenated",  #425 (line in Coconut source)
    "joinedWith",  #426 (line in Coconut source)
    "intercalated",  #427 (line in Coconut source)
    "unworded",  #428 (line in Coconut source)
    "unlined",  #429 (line in Coconut source)
    "spaced",  #430 (line in Coconut source)
    "commaSep",  #431 (line in Coconut source)
    "commaSpaceSep",  #432 (line in Coconut source)
    "took",  #433 (line in Coconut source)
    "dropped",  #434 (line in Coconut source)
    "splatWith",  #435 (line in Coconut source)
    "splat",  #436 (line in Coconut source)
    "splatOn",  #437 (line in Coconut source)
    "worded",  #438 (line in Coconut source)
    "lined",  #439 (line in Coconut source)
    "alteredWith",  #440 (line in Coconut source)
    "charsKeptIf",  #441 (line in Coconut source)
    "charsRemovedIf",  #442 (line in Coconut source)
    "replaced",  #443 (line in Coconut source)
    "uppercased",  #444 (line in Coconut source)
    "lowercased",  #445 (line in Coconut source)
    "titlecased",  #446 (line in Coconut source)
    "ltruncated",  #447 (line in Coconut source)
    "rtruncated",  #448 (line in Coconut source)
    "ctruncated",  #449 (line in Coconut source)
    "lpadded",  #450 (line in Coconut source)
    "rpadded",  #451 (line in Coconut source)
    "cpadded",  #452 (line in Coconut source)
    "lfixed",  #453 (line in Coconut source)
    "rfixed",  #454 (line in Coconut source)
    "cfixed",  #455 (line in Coconut source)
    "prefixed",  #456 (line in Coconut source)
    "suffixed",  #457 (line in Coconut source)
    "surrounded",  #458 (line in Coconut source)
    "enclosed",  #459 (line in Coconut source)
    "squoted",  #460 (line in Coconut source)
    "dquoted",  #461 (line in Coconut source)
    "parenthesised",  #462 (line in Coconut source)
    "squared",  #463 (line in Coconut source)
    "braced",  #464 (line in Coconut source)
    "angled",  #465 (line in Coconut source)
    "backticked",  #466 (line in Coconut source)
    "indented",  #467 (line in Coconut source)
    "indentedLines",  #468 (line in Coconut source)
    "reindented",  #469 (line in Coconut source)
    "roundedTo",  #470 (line in Coconut source)
    "truncatedTo",  #471 (line in Coconut source)
    "ceilingedTo",  #472 (line in Coconut source)
    "flooredTo",  #473 (line in Coconut source)
    "viewed",  #474 (line in Coconut source)
    "accessed",  #475 (line in Coconut source)
    "binPrefix",  #476 (line in Coconut source)
    "octPrefix",  #477 (line in Coconut source)
    "hexPrefix",  #478 (line in Coconut source)
    "list",  #479 (line in Coconut source)
    "qlist",  #480 (line in Coconut source)
    "ListFormat"]  #481 (line in Coconut source)
