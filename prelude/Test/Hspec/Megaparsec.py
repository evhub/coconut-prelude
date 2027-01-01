#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a086e28

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Test/Hspec/Megaparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Megaparsec (the hspec-megaparsec package): expectations about
Text.Megaparsec's parsers.

    parse(number, "", "12") `shouldParse` 12
    parse(number, "", "x") `shouldFailWith` err(0, utok("x") <> elabel("digit"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #14 (line in Coconut source)
from prelude.Test.HUnit import _shown  #15 (line in Coconut source)
from prelude.Test.Hspec.Expectations import Expectation  #16 (line in Coconut source)
from prelude.Test.Hspec.Expectations import expectationFailure  #16 (line in Coconut source)
from prelude.Test.Hspec.Expectations import shouldBe  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseError  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseErrorBundle  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Error import errorBundlePretty  #17 (line in Coconut source)
from prelude.Text.Megaparsec.State import State  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import initialState as _named_state  #19 (line in Coconut source)
from prelude.Text.Megaparsec.State import initialPosState as _named_pos_state  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.Error.Builder")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
import prelude.Text.Megaparsec.Error.Builder as _Builder  #24 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _Parsed = _coconut.TypeAliasType("_Parsed", 'Either[ParseErrorBundle, T.Any]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _Parsed = _coconut_type_alias('_Parsed', 'Either[ParseErrorBundle, T.Any]', _coconut.globals())  #27 (line in Coconut source)



_ok: Expectation = IO.__pure__(())  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


def _show_bundle(bundle: ParseErrorBundle) -> str:  #33 (line in Coconut source)
    return "".join(  #34 (line in Coconut source)
        [("  " + line if line else line) + "\n"  #35 (line in Coconut source)
        for line in errorBundlePretty(bundle).splitlines()])  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_bundle)  #33 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def shouldParse(result: _Parsed, expected: T.Any) -> Expectation:  #40 (line in Coconut source)
        """
    shouldParse :: (HasCallStack, ShowErrorComponent e, Show a, Eq a, ...) => Either (ParseErrorBundle s e) a -> a -> Expectation
    """  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(result)  #40 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #45 (line in Coconut source)
            bundle = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #45 (line in Coconut source)
            return expectationFailure(  #46 (line in Coconut source)
                f"expected: {_shown(expected)}\nbut parsing failed with error:\n{_show_bundle(bundle)}")  #47 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #49 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #49 (line in Coconut source)
            return shouldBe(x, expected)  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('1 result, expected', {"result": '_Parsed', "expected": 'T.Any', "return": 'Expectation'})  #40 (line in Coconut source)
    def shouldParse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    shouldParse :: (HasCallStack, ShowErrorComponent e, Show a, Eq a, ...) => Either (ParseErrorBundle s e) a -> a -> Expectation
    """  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_1  #45 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_2[0]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #45 (line in Coconut source)
                        _coconut_match_check_0 = None  #45 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #45 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #45 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #46 (line in Coconut source)
                    f"expected: {_shown(expected)}\nbut parsing failed with error:\n{_show_bundle(bundle)}")  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    _coconut_match_set_name_expected = _coconut_match_temp_4  #49 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #49 (line in Coconut source)

                return _coconut_tail_call_of(shouldBe)(x, expected)  #49 (line in Coconut source)



        if not _coconut_match_check_0:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def shouldParse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #40 (line in Coconut source)




if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def parseSatisfies(result: _Parsed, pred: _coconut.typing.Callable[[T.Any], bool]) -> Expectation:  #52 (line in Coconut source)
        """
    parseSatisfies :: (...) => Either (ParseErrorBundle s e) a -> (a -> Bool) -> Expectation
    """  #52 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #52 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #52 (line in Coconut source)
                pass  #52 (line in Coconut source)
            else:  #52 (line in Coconut source)
                _coconut.match_must_be_total(result)  #52 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #57 (line in Coconut source)
            bundle = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #57 (line in Coconut source)
            return expectationFailure(  #57 (line in Coconut source)
                "expected a parsed value to check against the predicate\nbut parsing failed with error:\n"  #58 (line in Coconut source)
                + _show_bundle(bundle))  #59 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #61 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #61 (line in Coconut source)
            return _ok if pred(x) else expectationFailure(  #61 (line in Coconut source)
                "the value did not satisfy the predicate: " + _shown(x))  #62 (line in Coconut source)


        raise _coconut.NotImplementedError  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('1 result, pred', {"result": '_Parsed', "pred": '_coconut.typing.Callable[[T.Any], bool]', "return": 'Expectation'})  #52 (line in Coconut source)
    def parseSatisfies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """
    parseSatisfies :: (...) => Either (ParseErrorBundle s e) a -> (a -> Bool) -> Expectation
    """  #52 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_7[0]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #57 (line in Coconut source)
                        _coconut_match_check_1 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #57 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #57 (line in Coconut source)
                    "expected a parsed value to check against the predicate\nbut parsing failed with error:\n"  #58 (line in Coconut source)
                    + _show_bundle(bundle))  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #61 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_9  #61 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #61 (line in Coconut source)
                        _coconut_match_check_1 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #61 (line in Coconut source)

                if pred(x):  #61 (line in Coconut source)
                    return _ok  #61 (line in Coconut source)
                return _coconut_tail_call_of(expectationFailure)(  #61 (line in Coconut source)
                    "the value did not satisfy the predicate: " + _shown(x))  #62 (line in Coconut source)



        if not _coconut_match_check_1:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseSatisfies', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #52 (line in Coconut source)




if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _should_fail(result: _Parsed) -> Expectation:  #66 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #66 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #66 (line in Coconut source)
                pass  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(result)  #66 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #68 (line in Coconut source)
            return _ok  #68 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #69 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #69 (line in Coconut source)
            return expectationFailure(  #69 (line in Coconut source)
                "the parser is expected to fail, but it parsed: " + _shown(x))  #70 (line in Coconut source)


        raise _coconut.NotImplementedError  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Parsed', "return": 'Expectation'})  #66 (line in Coconut source)
    def _should_fail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_2:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #68 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_2 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #68 (line in Coconut source)
                        _coconut_match_check_2 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #68 (line in Coconut source)
            if _coconut_match_check_2:  #68 (line in Coconut source)

                return _ok  #68 (line in Coconut source)

        if not _coconut_match_check_2:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #69 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_2 = True  #69 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #69 (line in Coconut source)
                        _coconut_match_check_2 = None  #69 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #69 (line in Coconut source)
            if _coconut_match_check_2:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #69 (line in Coconut source)
                    "the parser is expected to fail, but it parsed: " + _shown(x))  #70 (line in Coconut source)



        if not _coconut_match_check_2:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _should_fail', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #66 (line in Coconut source)




if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _should_succeed(result: _Parsed) -> Expectation:  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(result)  #74 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #76 (line in Coconut source)
            bundle = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #76 (line in Coconut source)
            return expectationFailure(  #76 (line in Coconut source)
                "the parser is expected to succeed, but it failed with:\n" + _show_bundle(bundle))  #77 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #79 (line in Coconut source)
            return _ok  #79 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Parsed', "return": 'Expectation'})  #74 (line in Coconut source)
    def _should_succeed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_3:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #76 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_16[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_3 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #76 (line in Coconut source)
                        _coconut_match_check_3 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_15, Left, 'Left', 1, ())  #76 (line in Coconut source)
            if _coconut_match_check_3:  #76 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #76 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #76 (line in Coconut source)
                    "the parser is expected to succeed, but it failed with:\n" + _show_bundle(bundle))  #77 (line in Coconut source)

        if not _coconut_match_check_3:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #79 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_3 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #79 (line in Coconut source)
                        _coconut_match_check_3 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_17, Right, 'Right', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_3:  #79 (line in Coconut source)

                return _ok  #79 (line in Coconut source)



        if not _coconut_match_check_3:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _should_succeed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #74 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def shouldFailOn(parser: _coconut.typing.Callable[[T.Any], _Parsed], inp: T.Any) -> Expectation:  #82 (line in Coconut source)
    """
    shouldFailOn :: (HasCallStack, Show a) => (s -> Either (ParseErrorBundle s e) a) -> s -> Expectation
    -- e.g. parse$(number, "") `shouldFailOn` "x"
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_should_fail)(parser(inp))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldFailOn)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def shouldSucceedOn(parser: _coconut.typing.Callable[[T.Any], _Parsed], inp: T.Any) -> Expectation:  #90 (line in Coconut source)
    """
    shouldSucceedOn :: (...) => (s -> Either (ParseErrorBundle s e) a) -> s -> Expectation
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_should_succeed)(parser(inp))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldSucceedOn)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def shouldFailWith(result: _Parsed, error: ParseError) -> Expectation:  #97 (line in Coconut source)
    """
    shouldFailWith :: (...) => Either (ParseErrorBundle s e) a -> ParseError s e -> Expectation
    -- (make the ParseError with err or errFancy)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(shouldFailWithM)(result, [error,])  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldFailWith)  #97 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def shouldFailWithM(result: _Parsed, errors: _coconut.typing.Iterable[ParseError]) -> Expectation:  #105 (line in Coconut source)
        """
    shouldFailWithM :: (...) => Either (ParseErrorBundle s e) a -> [ParseError s e] -> Expectation
    -- shouldFailWith, but for a parser with withRecovery that fails several times
    """  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(result)  #105 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #111 (line in Coconut source)
            bundle = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #111 (line in Coconut source)
            return _same_errors(bundle, fromList(list(errors)))  #111 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #112 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #112 (line in Coconut source)
            return expectationFailure(  #112 (line in Coconut source)
                "the parser is expected to fail, but it parsed: " + _shown(x))  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('1 result, errors', {"result": '_Parsed', "errors": '_coconut.typing.Iterable[ParseError]', "return": 'Expectation'})  #105 (line in Coconut source)
    def shouldFailWithM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    shouldFailWithM :: (...) => Either (ParseErrorBundle s e) a -> [ParseError s e] -> Expectation
    -- shouldFailWith, but for a parser with withRecovery that fails several times
    """  #105 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_4:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("errors" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("errors")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_20  #111 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_bundle = _coconut_match_temp_21[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_4 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #111 (line in Coconut source)
                        _coconut_match_check_4 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_19, Left, 'Left', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                bundle = _coconut_match_set_name_bundle  #111 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #111 (line in Coconut source)

                return _coconut_tail_call_of(_same_errors)(bundle, fromList(list(errors)))  #111 (line in Coconut source)

        if not _coconut_match_check_4:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2:  #112 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #112 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_4 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #112 (line in Coconut source)
                        _coconut_match_check_4 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_22, Right, 'Right', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(expectationFailure)(  #112 (line in Coconut source)
                    "the parser is expected to fail, but it parsed: " + _shown(x))  #113 (line in Coconut source)



        if not _coconut_match_check_4:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def shouldFailWithM', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #105 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def _same_errors(bundle: ParseErrorBundle, errors: NonEmpty[ParseError]) -> Expectation:  #117 (line in Coconut source)
    if bundle.bundleErrors == errors:  #118 (line in Coconut source)
        return _ok  #118 (line in Coconut source)
    return _coconut_tail_call_of(expectationFailure)(  #118 (line in Coconut source)
        "the parser is expected to fail with:\n"  #119 (line in Coconut source)
        + _show_bundle(bundle._replace(bundleErrors=errors))  #120 (line in Coconut source)
        + "but it failed with:\n"  #121 (line in Coconut source)
        + _show_bundle(bundle))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_errors)  #117 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _check_unconsumed(expected: T.Any, actual: T.Any) -> Expectation:  #126 (line in Coconut source)
    if expected == actual:  #127 (line in Coconut source)
        return _ok  #127 (line in Coconut source)
    return _coconut_tail_call_of(expectationFailure)(  #127 (line in Coconut source)
        f"the parser is expected to leave unconsumed input: {_shown(expected)}\nbut it left this: {_shown(actual)}")  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_unconsumed)  #126 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def failsLeaving(result: (_coconut.typing.Tuple[State, _Parsed]), rest: T.Any) -> Expectation:  #132 (line in Coconut source)
    """
    failsLeaving :: (HasCallStack, Show a, Eq s, Show s) => (State s e, Either (ParseErrorBundle s e) a) -> s -> Expectation
    -- e.g. runParser_(p, initialState("abd")) `failsLeaving` "d"
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_should_fail(result[1]), _check_unconsumed(rest, result[0].stateInput))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failsLeaving)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def succeedsLeaving(result: (_coconut.typing.Tuple[State, _Parsed]), rest: T.Any) -> Expectation:  #140 (line in Coconut source)
    """
    succeedsLeaving :: (...) => (State s e, Either (ParseErrorBundle s e) a) -> s -> Expectation
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_should_succeed(result[1]), _check_unconsumed(rest, result[0].stateInput))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(succeedsLeaving)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def initialState(inp: T.Any) -> State:  #147 (line in Coconut source)
    """
    initialState :: s -> State s e
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_named_state)("", inp)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialState)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def initialPosState(inp: T.Any) -> PosState:  #154 (line in Coconut source)
    """
    initialPosState :: s -> PosState s
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_named_pos_state)("", inp)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialPosState)  #154 (line in Coconut source)


__all__ = [  #161 (line in Coconut source)
    "shouldParse",  #162 (line in Coconut source)
    "parseSatisfies",  #163 (line in Coconut source)
    "shouldSucceedOn",  #164 (line in Coconut source)
    "shouldFailOn",  #165 (line in Coconut source)
    "shouldFailWith",  #166 (line in Coconut source)
    "shouldFailWithM",  #167 (line in Coconut source)
    "failsLeaving",  #168 (line in Coconut source)
    "succeedsLeaving",  #169 (line in Coconut source)
    "initialState",  #170 (line in Coconut source)
    "initialPosState"]  #171 (line in Coconut source)
__all__.extend(_Builder.__all__)  # NOQA (re-exported; pyright reads this form)  #173 (line in Coconut source)
