#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe407423a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/GraphViz/PreProcessing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.PreProcessing: Dot code without its comments, C preprocessor
lines, and split lines, and with strings joined by + made into one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.GraphViz.Exception import NotDotCode  #9 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import character  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import commit  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import many  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import matching  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import oneOf  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import runParser  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy1  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #10 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def preProcess(s: str) -> str:  #24 (line in Coconut source)
    """
    preProcess :: Text -> Text
    """  #27 (line in Coconut source)
    _coconut_case_match_to_0 = runParser(many(_next), s)  #28 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #29 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #29 (line in Coconut source)
        if TYPE_CHECKING:  #29 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #29 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #29 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut.unmatched  #29 (line in Coconut source)
            parts = _coconut.unmatched  #29 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #29 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #29 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #29 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #29 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_1[0]  #29 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #29 (line in Coconut source)
        if _coconut_case_match_check_0:  #29 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #29 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #29 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(parts), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #29 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #29 (line in Coconut source)
        return "".join(parts)  #29 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #30 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #30 (line in Coconut source)
                err = _coconut.unmatched  #30 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #30 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_3[0]  #30 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_case_match_check_0:  #30 (line in Coconut source)
                err = _coconut_match_set_name_err  #30 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #30 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(err), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #30 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #30 (line in Coconut source)
            return _coconut_tail_call_of(_not_dot)(err)  #30 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #28 (line in Coconut source)
        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #28 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #28 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #28 (line in Coconut source)
                    _coconut.match_already_handled()  #28 (line in Coconut source)
                else:  #28 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #28 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #28 (line in Coconut source)
            else:  #28 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #28 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #28 (line in Coconut source)

    raise _coconut_MatchError('match runParser(many(_next), s):', _coconut_case_match_to_0)  #28 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(preProcess)  #24 (line in Coconut source)


def _not_dot(err: str) -> T.NoReturn:  #33 (line in Coconut source)
    raise NotDotCode(err)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_dot)  #33 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _dropped(regex: str) -> Parse[str]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(matching(regex, "a comment").__fmap__)(lambda _: "")  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropped)  #37 (line in Coconut source)


_unwanted: Parse[str] = _dropped(  #40 (line in Coconut source)
    r"//[^\r\n]*|/\*(?s:.*?)\*/|(?:\r\n|\n|\r)\#[^\r\n]*|\\(?:\r\n|\n|\r)")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

_string: Parse[str] = then(  #44 (line in Coconut source)
    character('"'),  #45 (line in Coconut source)
    matching(r'(?:\\"|\\\\|[^"])*', "a string").__bind__(  #46 (line in Coconut source)
        lambda s: commit(character('"')).__fmap__(  #47 (line in Coconut source)
            lambda _: _re.sub(r"(\\[\"\\])|\\(?:\r\n|\n|\r)", r"\1", s))))  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

_strings: Parse[str] = sepBy1(  #53 (line in Coconut source)
    _string,  #54 (line in Coconut source)
    then(  #55 (line in Coconut source)
        many(oneOf([matching(r"\s+", "whitespace"), _unwanted])),  #56 (line in Coconut source)
        then(character("+"), many(oneOf([matching(r"\s+", "whitespace"), _unwanted]))))  #57 (line in Coconut source)
    ).__fmap__(lambda parts: '"' + "".join(parts) + '"')  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _html(gs: T.Any, s: str, pos: int) -> T.Any:  #62 (line in Coconut source)
    """An HTML label, as it is."""  #63 (line in Coconut source)
    return _coconut_tail_call_of(then(  #64 (line in Coconut source)
        character("<"),  #65 (line in Coconut source)
        many(matching("[^<>]+", "text").onFail(Parse(_html)))  #66 (line in Coconut source)
        ).__bind__(lambda parts: character(">").__fmap__(lambda _: "<" + "".join(parts) + ">")).run)(gs, s, pos)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #62 (line in Coconut source)


_next: Parse[str] = oneOf([  #70 (line in Coconut source)
    matching(r'[^\n\r\\/"<]+', "text"),  #71 (line in Coconut source)
    _strings,  #72 (line in Coconut source)
    Parse(_html),  #73 (line in Coconut source)
    _unwanted,  #74 (line in Coconut source)
    matching("(?s:.)", "a character")])  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "preProcess",]  #80 (line in Coconut source)
