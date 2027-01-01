#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c7434c9

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions: what other kinds of Markdown have, as values to add to
the syntax:
    commonmarkWith(Html, mathSpec <> smartPunctuationSpec <> defaultSyntaxSpec, "input", text)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



from prelude.Commonmark.Extensions.Alerts import alert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import alertClass  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import alertName  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import alertSpec  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import alertSvgText  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import AlertType  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import CautionAlert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import ImportantAlert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import NoteAlert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import TipAlert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import WarningAlert  #7 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import attributesSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import bracketedSpanSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import div_  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import fencedDivSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import pAttributes  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import rawAttributeSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Attributes import spanWith  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.AutoIdentifiers import autoIdentifiersAsciiSpec  #29 (line in Coconut source)
from prelude.Commonmark.Extensions.AutoIdentifiers import autoIdentifiersSpec  #29 (line in Coconut source)
from prelude.Commonmark.Extensions.Autolink import autolinkSpec  #33 (line in Coconut source)
from prelude.Commonmark.Extensions.DefinitionList import definitionList  #34 (line in Coconut source)
from prelude.Commonmark.Extensions.DefinitionList import definitionListSpec  #34 (line in Coconut source)
from prelude.Commonmark.Extensions.Emoji import emoji  #38 (line in Coconut source)
from prelude.Commonmark.Extensions.Emoji import emojiSpec  #38 (line in Coconut source)
from prelude.Commonmark.Extensions.FancyList import fancyListSpec  #39 (line in Coconut source)
from prelude.Commonmark.Extensions.Footnote import footnote  #40 (line in Coconut source)
from prelude.Commonmark.Extensions.Footnote import footnoteList  #40 (line in Coconut source)
from prelude.Commonmark.Extensions.Footnote import footnoteRef  #40 (line in Coconut source)
from prelude.Commonmark.Extensions.Footnote import footnoteSpec  #40 (line in Coconut source)
from prelude.Commonmark.Extensions.HardLineBreaks import hardLineBreaksSpec  #46 (line in Coconut source)
from prelude.Commonmark.Extensions.ImplicitHeadingReferences import implicitHeadingReferencesSpec  #47 (line in Coconut source)
from prelude.Commonmark.Extensions.Math import displayMath  #50 (line in Coconut source)
from prelude.Commonmark.Extensions.Math import inlineMath  #50 (line in Coconut source)
from prelude.Commonmark.Extensions.Math import mathSpec  #50 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import CenterAlignedCol  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import ColAlignment  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import DefaultAlignedCol  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import LeftAlignedCol  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import pipeTable  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import pipeTableSpec  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import RightAlignedCol  #51 (line in Coconut source)
from prelude.Commonmark.Extensions.RebaseRelativePaths import rebaseRelativePathsSpec  #60 (line in Coconut source)
from prelude.Commonmark.Extensions.Smart import doubleQuoted  #61 (line in Coconut source)
from prelude.Commonmark.Extensions.Smart import singleQuoted  #61 (line in Coconut source)
from prelude.Commonmark.Extensions.Smart import smartPunctuationSpec  #61 (line in Coconut source)
from prelude.Commonmark.Extensions.Strikethrough import strikethrough  #66 (line in Coconut source)
from prelude.Commonmark.Extensions.Strikethrough import strikethroughSpec  #66 (line in Coconut source)
from prelude.Commonmark.Extensions.Subscript import subscript  #67 (line in Coconut source)
from prelude.Commonmark.Extensions.Subscript import subscriptSpec  #67 (line in Coconut source)
from prelude.Commonmark.Extensions.Superscript import superscript  #68 (line in Coconut source)
from prelude.Commonmark.Extensions.Superscript import superscriptSpec  #68 (line in Coconut source)
from prelude.Commonmark.Extensions.TaskList import taskList  #69 (line in Coconut source)
from prelude.Commonmark.Extensions.TaskList import taskListSpec  #69 (line in Coconut source)
from prelude.Commonmark.Extensions.Wikilinks import TitleAfterPipe  #70 (line in Coconut source)
from prelude.Commonmark.Extensions.Wikilinks import TitleBeforePipe  #70 (line in Coconut source)
from prelude.Commonmark.Extensions.Wikilinks import TitlePosition  #70 (line in Coconut source)
from prelude.Commonmark.Extensions.Wikilinks import wikilink  #70 (line in Coconut source)
from prelude.Commonmark.Extensions.Wikilinks import wikilinksSpec  #70 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #77 (line in Coconut source)


def _all_of(specs: _coconut.typing.Iterable[SyntaxSpec]) -> SyntaxSpec:  #80 (line in Coconut source)
    return reduce(  #80 (line in Coconut source)
        lambda a, b: a.__mappend__(b), specs)  #81 (line in Coconut source)


#: gfmExtensions :: (Monad m, IsBlock il bl, …) => SyntaxSpec m il bl
#: -- what GitHub has
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #80 (line in Coconut source)


gfmExtensions = _all_of([  #87 (line in Coconut source)
    emojiSpec,  #88 (line in Coconut source)
    strikethroughSpec,  #89 (line in Coconut source)
    pipeTableSpec,  #90 (line in Coconut source)
    autolinkSpec,  #91 (line in Coconut source)
    autoIdentifiersSpec,  #92 (line in Coconut source)
    taskListSpec,  #93 (line in Coconut source)
    footnoteSpec,  #94 (line in Coconut source)
    alertSpec])  #95 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "alert",  #100 (line in Coconut source)
    "alertClass",  #101 (line in Coconut source)
    "alertName",  #102 (line in Coconut source)
    "alertSpec",  #103 (line in Coconut source)
    "alertSvgText",  #104 (line in Coconut source)
    "AlertType",  #105 (line in Coconut source)
    "CautionAlert",  #106 (line in Coconut source)
    "ImportantAlert",  #107 (line in Coconut source)
    "NoteAlert",  #108 (line in Coconut source)
    "TipAlert",  #109 (line in Coconut source)
    "WarningAlert",  #110 (line in Coconut source)
    "attributesSpec",  #111 (line in Coconut source)
    "bracketedSpanSpec",  #112 (line in Coconut source)
    "div_",  #113 (line in Coconut source)
    "fencedDivSpec",  #114 (line in Coconut source)
    "pAttributes",  #115 (line in Coconut source)
    "rawAttributeSpec",  #116 (line in Coconut source)
    "spanWith",  #117 (line in Coconut source)
    "autoIdentifiersAsciiSpec",  #118 (line in Coconut source)
    "autoIdentifiersSpec",  #119 (line in Coconut source)
    "autolinkSpec",  #120 (line in Coconut source)
    "definitionList",  #121 (line in Coconut source)
    "definitionListSpec",  #122 (line in Coconut source)
    "emoji",  #123 (line in Coconut source)
    "emojiSpec",  #124 (line in Coconut source)
    "fancyListSpec",  #125 (line in Coconut source)
    "footnote",  #126 (line in Coconut source)
    "footnoteList",  #127 (line in Coconut source)
    "footnoteRef",  #128 (line in Coconut source)
    "footnoteSpec",  #129 (line in Coconut source)
    "hardLineBreaksSpec",  #130 (line in Coconut source)
    "implicitHeadingReferencesSpec",  #131 (line in Coconut source)
    "displayMath",  #132 (line in Coconut source)
    "inlineMath",  #133 (line in Coconut source)
    "mathSpec",  #134 (line in Coconut source)
    "CenterAlignedCol",  #135 (line in Coconut source)
    "ColAlignment",  #136 (line in Coconut source)
    "DefaultAlignedCol",  #137 (line in Coconut source)
    "LeftAlignedCol",  #138 (line in Coconut source)
    "pipeTable",  #139 (line in Coconut source)
    "pipeTableSpec",  #140 (line in Coconut source)
    "RightAlignedCol",  #141 (line in Coconut source)
    "rebaseRelativePathsSpec",  #142 (line in Coconut source)
    "doubleQuoted",  #143 (line in Coconut source)
    "singleQuoted",  #144 (line in Coconut source)
    "smartPunctuationSpec",  #145 (line in Coconut source)
    "strikethrough",  #146 (line in Coconut source)
    "strikethroughSpec",  #147 (line in Coconut source)
    "subscript",  #148 (line in Coconut source)
    "subscriptSpec",  #149 (line in Coconut source)
    "superscript",  #150 (line in Coconut source)
    "superscriptSpec",  #151 (line in Coconut source)
    "taskList",  #152 (line in Coconut source)
    "taskListSpec",  #153 (line in Coconut source)
    "TitleAfterPipe",  #154 (line in Coconut source)
    "TitleBeforePipe",  #155 (line in Coconut source)
    "TitlePosition",  #156 (line in Coconut source)
    "wikilink",  #157 (line in Coconut source)
    "wikilinksSpec",  #158 (line in Coconut source)
    "gfmExtensions"]  #159 (line in Coconut source)
