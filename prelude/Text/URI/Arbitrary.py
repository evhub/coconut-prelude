#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x533b6918

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/URI/Arbitrary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Text.URI.Arbitrary: URIs for Test.QuickCheck."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #8 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #8 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #8 (line in Coconut source)
from prelude.Test.QuickCheck import frequency  #8 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #8 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #8 (line in Coconut source)
from prelude.Test.QuickCheck import listOf1  #8 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #8 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #8 (line in Coconut source)
from prelude.Test.QuickCheck import suchThat  #8 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #8 (line in Coconut source)
from prelude.Text.URI.Types import AnyQueryParam  #12 (line in Coconut source)
from prelude.Text.URI.Types import Authority  #12 (line in Coconut source)
from prelude.Text.URI.Types import Fragment  #12 (line in Coconut source)
from prelude.Text.URI.Types import Host  #12 (line in Coconut source)
from prelude.Text.URI.Types import PathPiece  #12 (line in Coconut source)
from prelude.Text.URI.Types import refined  #12 (line in Coconut source)
from prelude.Text.URI.Types import RText  #12 (line in Coconut source)
from prelude.Text.URI.Types import RTextLabel  #12 (line in Coconut source)
from prelude.Text.URI.Types import Scheme  #12 (line in Coconut source)
from prelude.Text.URI.Types import unRText  #12 (line in Coconut source)
from prelude.Text.URI.Types import URI  #12 (line in Coconut source)
from prelude.Text.URI.Types import UserInfo  #12 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    def arbitraryRText(part: RTextLabel) -> Gen[RText[T.Any]]:  #18 (line in Coconut source)
        """Text that's allowed in some part of a URI."""  #18 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Scheme, 'Scheme', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Host, 'Host', 0)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Scheme, _coconut.typing.cast(Scheme, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_0):  #21 (line in Coconut source)
            return _scheme.__fmap__(_coconut_partial(_refine, Scheme()))  #21 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Host, _coconut.typing.cast(Host, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #22 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_1):  #22 (line in Coconut source)
            return frequency([  #22 (line in Coconut source)
                (1, oneof([_ipv6, _ip_future]).__fmap__(lambda address: f"[{address}]")),  #23 (line in Coconut source)
                (2, _ipv4),  #24 (line in Coconut source)
                (4, _name),  #25 (line in Coconut source)
                (1, pure(""))  #26 (line in Coconut source)
                ]).__fmap__(_coconut_partial(_refine, Host()))  #27 (line in Coconut source)
        return arbitrary(str).__fmap__(_coconut_partial(_refine, part))  #28 (line in Coconut source)


else:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'RTextLabel', "return": 'Gen[RText[T.Any]]'})  #18 (line in Coconut source)
    def arbitraryRText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """Text that's allowed in some part of a URI."""  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Scheme if TYPE_CHECKING or _coconut_type(Scheme) is _coconut_type else _coconut_checkable(Scheme)):  #21 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Scheme, 'Scheme', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Scheme, 'Scheme', 0, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)

                return _coconut_tail_call_of(_scheme.__fmap__)(_coconut_partial(_refine, Scheme()))  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Host if TYPE_CHECKING or _coconut_type(Host) is _coconut_type else _coconut_checkable(Host)):  #22 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Host, 'Host', 0)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #22 (line in Coconut source)
                        _coconut_match_check_0 = None  #22 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Host, 'Host', 0, ())  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)

                return _coconut_tail_call_of(frequency([  #22 (line in Coconut source)
                    (1, oneof([_ipv6, _ip_future]).__fmap__(lambda address: f"[{address}]")),  #23 (line in Coconut source)
                    (2, _ipv4),  #24 (line in Coconut source)
                    (4, _name),  #25 (line in Coconut source)
                    (1, pure(""))  #26 (line in Coconut source)
                    ]).__fmap__)(_coconut_partial(_refine, Host()))  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #28 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_4  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                part = _coconut_match_set_name_part  #28 (line in Coconut source)

                return _coconut_tail_call_of(arbitrary(str).__fmap__)(_coconut_partial(_refine, part))  #28 (line in Coconut source)



        if not _coconut_match_check_0:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def arbitraryRText', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #18 (line in Coconut source)




@_coconut_tco  #31 (line in Coconut source)
def _refine(part: RTextLabel, text: str) -> RText[T.Any]:  #31 (line in Coconut source)
    _coconut_case_match_to_0 = refined(part, text)  #32 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #33 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #33 (line in Coconut source)
        x = _coconut.unmatched  #33 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #33 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #33 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #33 (line in Coconut source)
            _coconut_case_match_check_0 = True  #33 (line in Coconut source)
    if _coconut_case_match_check_0:  #33 (line in Coconut source)
        x = _coconut_match_set_name_x  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
        return x  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #34 (line in Coconut source)
            problem = _coconut.unmatched  #34 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #34 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #34 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_6[0]  #34 (line in Coconut source)
                _coconut_case_match_check_0 = True  #34 (line in Coconut source)
        if _coconut_case_match_check_0:  #34 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(problem))  #34 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #32 (line in Coconut source)
                _coconut.match_already_handled()  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #32 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #32 (line in Coconut source)

    raise _coconut_MatchError('return match refined(part, text):', _coconut_case_match_to_0)  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refine)  #31 (line in Coconut source)


_letter: Gen[str] = oneof([choose(("a", "z")), choose(("A", "Z"))])  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


@do  #40 (line in Coconut source)
@_coconut_lazy_annotated  #41 (line in Coconut source)
async def _a_scheme() -> Gen[str]:  #41 (line in Coconut source)
    first = await _letter  #42 (line in Coconut source)
    rest = await listOf(frequency([  #43 (line in Coconut source)
        (3, _letter), (1, choose(("0", "9"))), (1, elements("+-."))]))  #44 (line in Coconut source)
    return pure(first + "".join(rest))  #46 (line in Coconut source)



_scheme: Gen[str] = _a_scheme()  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

_ipv4: Gen[str] = vectorOf(4, choose((0, 255))).__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, str), (".".join, 0, False)))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@do  #54 (line in Coconut source)
@_coconut_lazy_annotated  #55 (line in Coconut source)
async def _an_ipv6() -> Gen[str]:  #55 (line in Coconut source)
    ends = await elements([True, False])  #56 (line in Coconut source)
    size = 6 if ends else 8  #57 (line in Coconut source)
    groups = await vectorOf(size, choose((0, 0xffff)))  #58 (line in Coconut source)
    written = [f"{group:x}" for group in groups]  #59 (line in Coconut source)
    end = [(await _ipv4),] if ends else []  #60 (line in Coconut source)
    if (await elements([True, False])):  #61 (line in Coconut source)
        return pure(":".join(written + end))  #62 (line in Coconut source)
    start = await choose((0, size - 1))  #63 (line in Coconut source)
    left_out = await choose((1, size - start))  #64 (line in Coconut source)
    return pure(  #65 (line in Coconut source)
        ":".join(written[:start]) + "::" + ":".join(written[start + left_out:] + end))  #66 (line in Coconut source)



_ipv6: Gen[str] = _an_ipv6()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


@do  #73 (line in Coconut source)
@_coconut_lazy_annotated  #74 (line in Coconut source)
async def _a_future_ip() -> Gen[str]:  #74 (line in Coconut source)
    version = await listOf1(elements("0123456789abcdef"))  #75 (line in Coconut source)
    rest = await listOf1(frequency([  #76 (line in Coconut source)
        (6, _letter), (2, choose(("0", "9"))), (2, elements("-._~!$&'()*+,;=:"))]))  #77 (line in Coconut source)
    return pure("v" + "".join(version) + "." + "".join(rest))  #79 (line in Coconut source)



_ip_future: Gen[str] = _a_future_ip()  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

_in_name: Gen[str] = suchThat(  #84 (line in Coconut source)
    arbitrary(str).__fmap__(_coconut.operator.itemgetter((_coconut.slice(None, 1)))), lambda c: c and (c.isalnum() or c in "-._~" or c > "\x7f"))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


@do  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
async def _a_label() -> Gen[str]:  #90 (line in Coconut source)
    first = await _in_name  #91 (line in Coconut source)
    middle = await listOf(  #92 (line in Coconut source)
        frequency([(6, _in_name), (2, pure("-")), (1, elements("!$&'()*+,;="))]))  #93 (line in Coconut source)
    last = await _in_name  #95 (line in Coconut source)
    return pure(first + "".join(middle) + last)  #96 (line in Coconut source)



_name: Gen[str] = resize(5, listOf1(_a_label())).__fmap__(".".join)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _an_authority() -> Gen[Authority]:  #103 (line in Coconut source)
    user = await arbitrary(Maybe[UserInfo])  #104 (line in Coconut source)
    host = await arbitrary(RText[Host])  #105 (line in Coconut source)
    port = await arbitrary(Maybe[int])  #106 (line in Coconut source)
    return pure(Authority(user, host, port.__fmap__(abs)))  #107 (line in Coconut source)


#: who a URI belongs to

arbitraryAuthority: Gen[Authority] = _an_authority()  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


@do  #114 (line in Coconut source)
@_coconut_lazy_annotated  #115 (line in Coconut source)
async def _a_uri() -> Gen[URI]:  #115 (line in Coconut source)
    scheme = await arbitrary(Maybe[RText[Scheme]])  #116 (line in Coconut source)
    authority = await arbitrary(Either[bool, Authority])  #117 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[RText[PathPiece]]  #118 (line in Coconut source)
    pieces = await arbitrary(_coconut.Annotated['_coconut.typing.Sequence[RText[PathPiece]]', _coconut_type_expr_0])  #118 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[AnyQueryParam]  #119 (line in Coconut source)
    query = await arbitrary(_coconut.Annotated['_coconut.typing.Sequence[AnyQueryParam]', _coconut_type_expr_1])  #119 (line in Coconut source)
    fragment = await arbitrary(Maybe[RText[Fragment]])  #120 (line in Coconut source)
    return pure(  #121 (line in Coconut source)
        URI(scheme, authority, _path(authority, pieces), tuple(query), fragment))  #122 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    def _path(authority: Either[bool, Authority], pieces: _coconut.typing.Sequence[RText[PathPiece]]) -> _coconut.typing.Sequence[RText[PathPiece]]:  #126 (line in Coconut source)
        """A path that's read again as it was: without empty pieces at its start."""  #126 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #126 (line in Coconut source)
            if _coconut.isinstance(authority, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(authority, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #126 (line in Coconut source)
                pass  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                _coconut.match_must_be_total(authority)  #126 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(authority, Right):  #132 (line in Coconut source)
            return tuple(pieces)  #132 (line in Coconut source)
        if _coconut.isinstance(authority, Left):  #133 (line in Coconut source)
            absolute = _coconut.data_fields_tuple(_coconut.fields_of(Left)(authority))[0]  #133 (line in Coconut source)
            return (tuple(dropwhile(_coconut_base_compose(unRText, ((_coconut.operator.not_), 0, False)), pieces))  #134 (line in Coconut source)
                or ((RText("", ""),) if absolute else ()))  #135 (line in Coconut source)


        #: any URI or relative reference
        raise _coconut.NotImplementedError  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_match_params('1 authority, pieces', {"authority": 'Either[bool, Authority]', "pieces": '_coconut.typing.Sequence[RText[PathPiece]]', "return": '_coconut.typing.Sequence[RText[PathPiece]]'})  #126 (line in Coconut source)
    def _path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """A path that's read again as it was: without empty pieces at its start."""  #126 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pieces" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pieces")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #132 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_temp_8  #132 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #132 (line in Coconut source)
                        _coconut_match_check_1 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Right, 'Right', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #132 (line in Coconut source)

                return tuple(pieces)  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pieces" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pieces")  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #133 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    _coconut_match_set_name_pieces = _coconut_match_temp_11  #133 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_absolute = _coconut_match_temp_12[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                absolute = _coconut_match_set_name_absolute  #133 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #133 (line in Coconut source)

                return (tuple(dropwhile(_coconut_base_compose(unRText, ((_coconut.operator.not_), 0, False)), pieces))  #134 (line in Coconut source)
                    or ((RText("", ""),) if absolute else ()))  #135 (line in Coconut source)




        if not _coconut_match_check_1:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _path', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #126 (line in Coconut source)




arbitraryURI: Gen[URI] = _a_uri()  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "arbitraryRText",  #144 (line in Coconut source)
    "arbitraryURI"]  #145 (line in Coconut source)
