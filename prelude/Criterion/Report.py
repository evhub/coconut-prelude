#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2bb46085

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Criterion/Report.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Report: a page with charts of the results, or whatever else a
Mustache template makes of them.

A template has {{{json}}}, which is all of the reports, and {{{criterion-css}}}
and {{{js-criterion}}}, which are the default page's. {{#include}}path{{/include}}
puts in another file.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os.path as _path  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)

from prelude.base.classes import liftIO  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import ioError  #15 (line in Coconut source)
from prelude.base.io import readFile  #15 (line in Coconut source)
from prelude.base.io import userError  #15 (line in Coconut source)
from prelude.base.io import writeFile  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Criterion.EmbeddedData import criterion_css  #18 (line in Coconut source)
from prelude.Criterion.EmbeddedData import criterion_js  #18 (line in Coconut source)
from prelude.Criterion.EmbeddedData import templates  #18 (line in Coconut source)
from prelude.Criterion.Monad import Criterion  #19 (line in Coconut source)
from prelude.Criterion.Monad import getConfig  #19 (line in Coconut source)
from prelude.Criterion.Types import KDE  #20 (line in Coconut source)
from prelude.Criterion.Types import Report  #20 (line in Coconut source)
from prelude.Data.Aeson import encode  #21 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #22 (line in Coconut source)
from prelude.Text.Mustache import compileTemplate  #23 (line in Coconut source)
from prelude.Text.Mustache import substitute  #23 (line in Coconut source)


class TemplateException(Exception):  #26 (line in Coconut source)
    """
    data TemplateException = TemplateNotFound FilePath
    """  #29 (line in Coconut source)


class TemplateNotFound(TemplateException):  #32 (line in Coconut source)
    """No template has this name."""  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def tidyTails(kde: KDE) -> KDE:  #36 (line in Coconut source)
    """
    tidyTails :: KDE -> KDE
    -- without the ends that are too low to see
    """  #40 (line in Coconut source)
    _coconut_where_tiny_0 = (max(kde.kdePDF) - min(kde.kdePDF)) * 0.005  #44 (line in Coconut source)
    _coconut_where_shown_0 = [i for i, x in enumerate(kde.kdePDF) if abs(x) > _coconut_where_tiny_0] or [0,]  #45 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_last_0 = _coconut_where_shown_0[0], _coconut_where_shown_0[-1]  #46 (line in Coconut source)


    return _coconut_tail_call_of(kde._replace)(  #41 (line in Coconut source)
        kdeValues=kde.kdeValues[_coconut_where_first_0:_coconut_where_last_0 + 1], kdePDF=kde.kdePDF[_coconut_where_first_0:_coconut_where_last_0 + 1])  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tidyTails)  #36 (line in Coconut source)


@do  #49 (line in Coconut source)
async def report(reports: _coconut.typing.Sequence[Report]) -> Criterion[Unit]:  #50 (line in Coconut source)
    """
    report :: [Report] -> Criterion ()
    -- writes the reportFile, if there is one
    """  #54 (line in Coconut source)
    config = await getConfig  #55 (line in Coconut source)
    _coconut_case_match_to_0 = config.reportFile  #56 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #57 (line in Coconut source)
        path = _coconut_sentinel  #57 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #57 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #57 (line in Coconut source)
            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
    if _coconut_case_match_check_0:  #57 (line in Coconut source)
        path = _coconut_match_set_name_path  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
        template = await liftIO(loadTemplate([".",], config.template))  #58 (line in Coconut source)
        page = await liftIO(formatReport(reports, template))  #59 (line in Coconut source)
        return liftIO(writeFile(path, page))  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        return pure(())  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #49 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _json(reports: _coconut.typing.Sequence[Report]) -> str:  #65 (line in Coconut source)
    """The reports, in a form that can be anywhere on a page."""  #66 (line in Coconut source)
    _coconut_where_tidy_0 = [  #70 (line in Coconut source)
        r._replace(reportKDEs=[tidyTails(kde) for kde in r.reportKDEs])  #71 (line in Coconut source)
        for r in reports]  #72 (line in Coconut source)


    return _coconut_tail_call_of(_re.sub)(  #67 (line in Coconut source)
        r"[<>&+\u2028\u2029]", lambda m: f"\\u{ord(m[0]):04x}", encode(_coconut_where_tidy_0).decode())  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json)  #65 (line in Coconut source)


@do  #76 (line in Coconut source)
async def formatReport(reports: _coconut.typing.Sequence[Report], template: str) -> IO[str]:  #77 (line in Coconut source)
    """
    formatReport :: [Report] -> Text -> IO Text
    -- fills in a Mustache template
    """  #81 (line in Coconut source)
    included = await _including(template)  #82 (line in Coconut source)
    _coconut_case_match_to_1 = compileTemplate("template", included)  #83 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #84 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #84 (line in Coconut source)
        err = _coconut_sentinel  #84 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #84 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_1[0]  #84 (line in Coconut source)
            _coconut_case_match_check_1 = True  #84 (line in Coconut source)
    if _coconut_case_match_check_1:  #84 (line in Coconut source)
        err = _coconut_match_set_name_err  #84 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #84 (line in Coconut source)
        return ioError(userError(show(err)))  #85 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #86 (line in Coconut source)
            _coconut_match_set_name_compiled = _coconut_sentinel  #86 (line in Coconut source)
            compiled = _coconut_sentinel  #86 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #86 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                _coconut_match_set_name_compiled = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                _coconut_case_match_check_1 = True  #86 (line in Coconut source)
        if _coconut_case_match_check_1:  #86 (line in Coconut source)
            compiled = _coconut_match_set_name_compiled  #86 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #86 (line in Coconut source)
            return pure(substitute(compiled, {  #87 (line in Coconut source)
                "json": _json(reports),  #88 (line in Coconut source)
                "criterion-css": criterion_css,  #89 (line in Coconut source)
                "js-criterion": criterion_js}))  #90 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #83 (line in Coconut source)
                _coconut.match_already_handled()  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #83 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatReport)  #76 (line in Coconut source)


@do  #94 (line in Coconut source)
async def _including(template: str) -> IO[str]:  #95 (line in Coconut source)
    start, found, rest = template.partition("{{#include}}")  #96 (line in Coconut source)
    if not found:  #97 (line in Coconut source)
        return pure(template)  #98 (line in Coconut source)
    path, _, end = rest.partition("{{/include}}")  #99 (line in Coconut source)
    contents = await includeFile([".",], path.strip())  #100 (line in Coconut source)
    others = await _including(end)  #101 (line in Coconut source)
    return pure(start + contents + others)  #102 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_including)  #94 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def includeFile(directories: _coconut.typing.Sequence[str], name: str) -> IO[str]:  #105 (line in Coconut source)
    """
    includeFile :: MonadIO m => [FilePath] -> FilePath -> m Text
    -- the first one there is, or nothing
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_first_file)([_path.join(directory, name) for directory in directories], pure(""))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(includeFile)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def loadTemplate(directories: _coconut.typing.Sequence[str], name: str) -> IO[str]:  #113 (line in Coconut source)
    """
    loadTemplate :: [FilePath] -> FilePath -> IO Text
    -- a file, if it has a slash in it; or name.tpl in one of the directories,
    --  or one of Criterion's, "default" and "json"
    """  #118 (line in Coconut source)
    _coconut_where_own_0: IO[str] = (  #125 (line in Coconut source)
        pure(templates[name])  #126 (line in Coconut source)
        if name in templates  #127 (line in Coconut source)
        else ioError(TemplateNotFound(name)))  #128 (line in Coconut source)


    if any(map(isPathSeparator, name)):  #120 (line in Coconut source)
        return _coconut_tail_call_of(readFile)(name)  #120 (line in Coconut source)
    return _coconut_tail_call_of(_first_file)(  #121 (line in Coconut source)
            [_path.join(directory, name + ".tpl") for directory in directories], _coconut_where_own_0)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadTemplate)  #113 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _first_file(paths: _coconut.typing.Sequence[str], otherwise: IO[str]) -> IO[str]:  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _coconut_lambda_0(found: _coconut.typing.Sequence[str]):  #133 (line in Coconut source)
        if found:  #134 (line in Coconut source)
            return _coconut_tail_call_of(readFile)(found[0])  #134 (line in Coconut source)
        return otherwise  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str})  #133 (line in Coconut source)



    return _coconut_tail_call_of(IO(lambda: [path for path in paths if _path.isfile(path)]).__bind__)(_coconut_lambda_0)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_file)  #132 (line in Coconut source)


__all__ = [  #138 (line in Coconut source)
    "TemplateException",  #139 (line in Coconut source)
    "TemplateNotFound",  #140 (line in Coconut source)
    "tidyTails",  #141 (line in Coconut source)
    "report",  #142 (line in Coconut source)
    "formatReport",  #143 (line in Coconut source)
    "includeFile",  #144 (line in Coconut source)
    "loadTemplate"]  #145 (line in Coconut source)
