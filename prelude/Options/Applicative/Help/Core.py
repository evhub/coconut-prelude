#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa411679e

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Options/Applicative/Help/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.Help.Core: the usage line and the list of options.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Options.Applicative.Common import treeMapParser  #9 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParser  #9 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import Chunk  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import noChunk  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import chunked  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import extractChunk  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import isEmpty  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import stringChunk  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import tabulate  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import vcatChunks  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import vsepChunks  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import _coconut_op_U3c_U3c_U2b_U3e_U3e  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import _coconut_op_U3c_U3c_U2f_U3e_U3e  #10 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import Doc  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import pretty  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import align  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import brackets  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import group  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import hsep  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import indent  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import parens  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import above  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import altSep  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import groupOrNestLine  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import hangAtIfOver  #23 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserHelp  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdReader  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import Hidden  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import optionNames  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import OptTree  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import Leaf  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import MultNode  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import AltNode  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import BindNode  #37 (line in Coconut source)
from prelude.Options.Applicative.Types import filterOptional  #37 (line in Coconut source)


# How much an option (or a group of them) needs parentheses:
_NEVER, _MAYBE, _ALWAYS = range(3)  #55 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    _Desc = _coconut.TypeAliasType("_Desc", '(_coconut.typing.Tuple[Chunk[Doc], int])')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _Desc = _coconut_type_alias('_Desc', '(_coconut.typing.Tuple[Chunk[Doc], int])', _coconut.globals())  #57 (line in Coconut source)



def _names(o: Option) -> T.List[str]:  #60 (line in Coconut source)
    """An option's names, short ones first."""  #61 (line in Coconut source)
    return sorted(optionNames(o), key=lambda name: (name.startswith("--"), name))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #60 (line in Coconut source)


def _describe(  #65 (line in Coconut source)
    prefs: ParserPrefs,  #66 (line in Coconut source)
    separator: str,  #67 (line in Coconut source)
    show_hidden: bool,  #68 (line in Coconut source)
    only_global: bool,  #69 (line in Coconut source)
    o: Option  #70 (line in Coconut source)
    ) -> _Desc:  #71 (line in Coconut source)
    """An option's names and metavar (if it's to be shown)."""  #72 (line in Coconut source)
    _coconut_where_props_0 = o.optProps  #78 (line in Coconut source)
    _coconut_where_names_0 = _names(o)  #79 (line in Coconut source)
    _coconut_where_meta_0 = stringChunk(_coconut_where_props_0.propMetaVar)  #80 (line in Coconut source)
    _coconut_where_shown_0 = stringChunk(separator.join(_coconut_where_names_0))  #81 (line in Coconut source)
    _coconut_where_equals_0 = (  #82 (line in Coconut source)
        prefs.prefHelpLongEquals  #83 (line in Coconut source)
        and not isEmpty(_coconut_where_meta_0)  #84 (line in Coconut source)
        and bool(_coconut_where_names_0) and  #85 (line in Coconut source)
        _coconut_where_names_0[-1].startswith("--"))  #86 (line in Coconut source)
    _coconut_where_desc_0 = (  #88 (line in Coconut source)
        _coconut_where_shown_0.__mappend__(stringChunk("=")).__mappend__(_coconut_where_meta_0) if _coconut_where_equals_0 else (_coconut_op_U3c_U3c_U2b_U3e_U3e)(_coconut_where_shown_0, _coconut_where_meta_0))  #89 (line in Coconut source)


# The usage line:


    return (  #73 (line in Coconut source)
        noChunk if only_global and not _coconut_where_props_0.propShowGlobal or (isinstance)(_coconut_where_props_0.propVisibility, Hidden) and not show_hidden  #74 (line in Coconut source)
        else fmap((ident if (__coconut_none_coalesce_0__ := _coconut_where_props_0.propDescMod) is None else __coconut_none_coalesce_0__), _coconut_where_desc_0),  #75 (line in Coconut source)
        min(len(_coconut_where_names_0), _ALWAYS))  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #65 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _wrap(limit: int, desc: _Desc) -> Chunk[Doc]:  #98 (line in Coconut source)
    """A description, in parentheses if it needs them more than limit."""  #99 (line in Coconut source)
    _coconut_where_chunk_0, _coconut_where_needs_0 = desc  #101 (line in Coconut source)


    if _coconut_where_needs_0 > limit:  #100 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(parens, _coconut_where_chunk_0)  #100 (line in Coconut source)
    return _coconut_where_chunk_0  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #98 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def _alternatives(descs: T.List[_Desc]) -> _Desc:  #104 (line in Coconut source)

        if _coconut.isinstance(descs, _coconut.abc.Sequence) and _coconut.len(descs) == 1:  #106 (line in Coconut source)
            desc = descs[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            return desc  #106 (line in Coconut source)
        return (  #107 (line in Coconut source)
            reduce(_coconut_partial(chunked, altSep), map(_coconut_partial(_wrap, _MAYBE), descs), noChunk), _ALWAYS)  #108 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 descs', {"descs": 'T.List[_Desc]', "return": '_Desc'})  #104 (line in Coconut source)
    def _alternatives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #106 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #106 (line in Coconut source)
                    _coconut_match_set_name_desc = _coconut_match_temp_0[0]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                desc = _coconut_match_set_name_desc  #106 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #106 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _alternatives:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                return desc  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("descs" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("descs")  #107 (line in Coconut source)
                _coconut_match_set_name_descs = _coconut_match_temp_1  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                descs = _coconut_match_set_name_descs  #107 (line in Coconut source)

                return (reduce(_coconut_partial(chunked, altSep), map(_coconut_partial(_wrap, _MAYBE), descs), noChunk), _ALWAYS)  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alternatives:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    def _fold(prefs: ParserPrefs, tree: OptTree) -> _Desc:  #112 (line in Coconut source)
        """The usage of a tree of described options."""  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(MultNode, 1)[0] or MultNode) or _coconut.isinstance(tree, _coconut.unhandled_data_type(AltNode, 2)[0] or AltNode) or _coconut.isinstance(tree, _coconut.unhandled_data_type(BindNode, 1)[0] or BindNode):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #112 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MultNode, 'MultNode', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, AltNode, 'AltNode', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, BindNode, 'BindNode', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #115 (line in Coconut source)
            desc = _coconut.fields_of(Leaf)(tree)[0]  #115 (line in Coconut source)
            return desc  #115 (line in Coconut source)
        if _coconut.isinstance(tree, MultNode):  #116 (line in Coconut source)
            _coconut_case_trees_0 = _coconut.fields_of(MultNode)(tree)[0]  #116 (line in Coconut source)
            return (reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(_coconut_base_compose(_coconut_partial(_fold, prefs), (_coconut_partial(_wrap, _MAYBE), 0, False)), _coconut_case_trees_0), noChunk),  #117 (line in Coconut source)
                _NEVER if len(_coconut_case_trees_0) == 1 else _MAYBE)  #118 (line in Coconut source)
        if _coconut.isinstance(tree, AltNode):  #120 (line in Coconut source)
            optional = _coconut.fields_of(AltNode)(tree)[0]  #120 (line in Coconut source)
            _coconut_case_trees_1 = _coconut.fields_of(AltNode)(tree)[1]  #120 (line in Coconut source)
            _coconut_where_desc_1 = _alternatives(  #122 (line in Coconut source)
                [d for d in map(_coconut_partial(_fold, prefs), _coconut_case_trees_1) if not isEmpty(d[0])])  #123 (line in Coconut source)
            return (fmap(groupOrNestLine, fmap(brackets, _coconut_where_desc_1[0]) if optional else _wrap(_MAYBE, _coconut_where_desc_1)), _NEVER)  #121 (line in Coconut source)

        if _coconut.isinstance(tree, BindNode):  #125 (line in Coconut source)
            _coconut_case_tree_0 = _coconut.fields_of(BindNode)(tree)[0]  #125 (line in Coconut source)
            _coconut_where_rendered_0 = _wrap(_NEVER, _fold(prefs, _coconut_case_tree_0))  #127 (line in Coconut source)


            return ((bind)(_coconut_where_rendered_0, (lambda r: Chunk(Just(r + prefs.prefMultiSuffix)))), _NEVER)  #126 (line in Coconut source)

        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_match_params('2 prefs, tree', {"prefs": 'ParserPrefs', "tree": 'OptTree', "return": '_Desc'})  #112 (line in Coconut source)
    def _fold(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """The usage of a tree of described options."""  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Leaf):  #115 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_desc = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                desc = _coconut_match_set_name_desc  #115 (line in Coconut source)

                return desc  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MultNode):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MultNode, 'MultNode', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_5[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #116 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #116 (line in Coconut source)

                return (reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(_coconut_base_compose(_coconut_partial(_fold, prefs), (_coconut_partial(_wrap, _MAYBE), 0, False)), trees), noChunk),  #117 (line in Coconut source)
                    _NEVER if len(trees) == 1 else _MAYBE)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, AltNode):  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, AltNode, 'AltNode', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_optional = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_7[1]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #120 (line in Coconut source)
                optional = _coconut_match_set_name_optional  #120 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #120 (line in Coconut source)

                _coconut_where_desc_1 = _alternatives(  #122 (line in Coconut source)
                    [d for d in map(_coconut_partial(_fold, prefs), trees) if not isEmpty(d[0])])  #123 (line in Coconut source)
                return (fmap(groupOrNestLine, fmap(brackets, _coconut_where_desc_1[0]) if optional else _wrap(_MAYBE, _coconut_where_desc_1)), _NEVER)  #121 (line in Coconut source)


        if not _coconut_match_check_1:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, BindNode):  #125 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BindNode, 'BindNode', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_9[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #125 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #125 (line in Coconut source)

                _coconut_where_rendered_0 = _wrap(_NEVER, _fold(prefs, tree))  #127 (line in Coconut source)


                return ((bind)(_coconut_where_rendered_0, (lambda r: Chunk(Just(r + prefs.prefMultiSuffix)))), _NEVER)  #126 (line in Coconut source)


        if _coconut_match_check_1 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #126 (line in Coconut source)
def _usage(prefs: ParserPrefs, p: Parser, among: _coconut.typing.Callable[[OptTree], OptTree]) -> Chunk[Doc]:  #130 (line in Coconut source)
    return _coconut_tail_call_of((_wrap))(_MAYBE,  #131 (line in Coconut source)
        (_fold)(prefs,  #134 (line in Coconut source)
        (among)(  #133 (line in Coconut source)
        treeMapParser(lambda _, o: _describe(prefs, "|", False, False, o), p))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_usage)  #130 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def briefDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #139 (line in Coconut source)
    """
    briefDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the options in the usage line
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_usage)(prefs, p, ident)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(briefDesc)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def missingDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #147 (line in Coconut source)
    """
    missingDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- only what's required
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_usage)(prefs, p, filterOptional)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingDesc)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def parserUsage(prefs: ParserPrefs, p: Parser, progn: str) -> Doc:  #155 (line in Coconut source)
    """
    parserUsage :: ParserPrefs -> Parser a -> String -> Doc
    """  #158 (line in Coconut source)
    _coconut_where_brief_0 = briefDesc(prefs, p)  #165 (line in Coconut source)


# The list of options:


    return _coconut_tail_call_of(group)(  #159 (line in Coconut source)
        hsep(  #160 (line in Coconut source)
            ["Usage:", progn]  #161 (line in Coconut source)
            + ([] if isEmpty(_coconut_where_brief_0) else [hangAtIfOver(9, prefs.prefBriefHangPoint, extractChunk(_coconut_where_brief_0)),])))  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserUsage)  #155 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[T.Tuple[str, ...], (_coconut.typing.Tuple[Doc, Doc])])')  # type: _coconut.typing.TypeAlias  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[T.Tuple[str, ...], (_coconut.typing.Tuple[Doc, Doc])])', _coconut.globals())  #171 (line in Coconut source)



def _option_row(prefs: ParserPrefs, only_global: bool, o: Option) -> T.List[_Row]:  #174 (line in Coconut source)
    """An option's group, and its line in the list, if it has any help."""  #175 (line in Coconut source)
    _coconut_where_props_1 = o.optProps  #180 (line in Coconut source)
    _coconut_where_name_0, _coconut_where___0 = _describe(prefs, ",", True, only_global, o)  #181 (line in Coconut source)
    _coconut_where_default_0 = (  #182 (line in Coconut source)
        noChunk  #183 (line in Coconut source)
        if _coconut_where_props_1.propShowDefault is None  #184 (line in Coconut source)
        else stringChunk(f"(default: {_coconut_where_props_1.propShowDefault})"))  #185 (line in Coconut source)


    return ([] if  #176 (line in Coconut source)
        isEmpty(_coconut_where_name_0) or isEmpty(_coconut_where_props_1.propHelp)  #177 (line in Coconut source)
        else [(_coconut_where_props_1.propGroup, (extractChunk(_coconut_where_name_0), align(extractChunk((_coconut_op_U3c_U3c_U2f_U3e_U3e)(_coconut_where_props_1.propHelp, _coconut_where_default_0))))),])  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_row)  #174 (line in Coconut source)


def _level(groups: T.Tuple[str, ...]) -> int:  #189 (line in Coconut source)
    return max(0, len(groups) - 1)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_level)  #189 (line in Coconut source)


def _titled(  #192 (line in Coconut source)
    default: str, printed_and_docs: (_coconut.typing.Tuple[T.FrozenSet[str], T.Tuple[Chunk[Doc], ...]]), entry: (_coconut.typing.Tuple[T.Tuple[str, ...], Chunk[Doc]])) -> (  #193 (line in Coconut source)
    _coconut.typing.Tuple[T.FrozenSet[str], T.Tuple[Chunk[Doc], ...]]):  #194 (line in Coconut source)
    """
    Adds a group of options, with its title and those of the groups that it's
    in that haven't been printed yet:

    Outer
      --one INT      ...

    - Inner
        --two INT    ...
    """  #204 (line in Coconut source)
    _coconut_where_printed_0, _coconut_where_docs_0 = printed_and_docs  #206 (line in Coconut source)
    _coconut_where_groups_0, _coconut_where_table_0 = entry  #207 (line in Coconut source)
    *_coconut_where_outer_0, _coconut_where_title_0 = _coconut_where_groups_0 or (default,)  #208 (line in Coconut source)
    _coconut_where_parents_0 = [  #209 (line in Coconut source)
        Chunk(Just(_title(i, name)))  #210 (line in Coconut source)
        for i, name in enumerate(_coconut_where_outer_0)  #211 (line in Coconut source)
        if name not in _coconut_where_printed_0]  #212 (line in Coconut source)
    _coconut_where_own_0 = fmap(  #214 (line in Coconut source)
        lambda doc:  #215 (line in Coconut source)
            ((above)(_title(0, _coconut_where_title_0), doc) if not  #216 (line in Coconut source)
            _coconut_where_outer_0 else indent(  #217 (line in Coconut source)
                2 * (_level(_coconut_where_groups_0) - 1), (above)(pretty(f"- {_coconut_where_title_0}"), indent(2, doc))))  #218 (line in Coconut source)
        , _coconut_where_table_0)  #220 (line in Coconut source)


    return (_coconut_where_printed_0 | frozenset(_coconut_where_groups_0), _coconut_where_docs_0 + (vcatChunks([*_coconut_where_parents_0, _coconut_where_own_0]),))  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_titled)  #192 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _title(level: int, name: str) -> Doc:  #225 (line in Coconut source)
    if level:  #226 (line in Coconut source)
        return _coconut_tail_call_of(indent)(2 * (level - 1), f"- {name}")  #226 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(name)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #225 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _options_desc(only_global: bool, prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #230 (line in Coconut source)
    _coconut_where_default_1 = "Global options:" if only_global else "Available options:"  #232 (line in Coconut source)
    _coconut_where_rows_0 = (  #233 (line in Coconut source)
        (list)(  #236 (line in Coconut source)
        (flatten)(  #235 (line in Coconut source)
        mapParser(lambda _, o: _option_row(prefs, only_global, o), p))))  #234 (line in Coconut source)
    _coconut_where_deepest_0 = max((_level(groups) for groups, _ in _coconut_where_rows_0), default=0)  #238 (line in Coconut source)
    _coconut_where_tables_0 = [(  #239 (line in Coconut source)
            groups,  #242 (line in Coconut source)
            tabulate(  #243 (line in Coconut source)
                prefs.prefTabulateFill,  #244 (line in Coconut source)
                [(n, indent(2 * (_coconut_where_deepest_0 - _level(groups)), h)) for n, h in table]))  #245 (line in Coconut source)
        for groups, table in collectby(_coconut.operator.itemgetter((0)), _coconut_where_rows_0, _coconut.operator.itemgetter((1))).items()]  #248 (line in Coconut source)


    return _coconut_tail_call_of(vsepChunks)(reduce(_coconut_partial(_titled, _coconut_where_default_1), _coconut_where_tables_0, (frozenset(), ()))[1])  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options_desc)  #230 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def fullDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #252 (line in Coconut source)
    """
    fullDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the list of options
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_options_desc)(False, prefs, p)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullDesc)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def globalDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #260 (line in Coconut source)
    """
    globalDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the list of options, as those of a command's parent
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_options_desc)(True, prefs, p)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globalDesc)  #260 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    def _commands(prefs: ParserPrefs, o: Option) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]:  #268 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Option, 'Option', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CmdReader, 'CmdReader', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        if _coconut.isinstance(o, Option) and _coconut.bool():  #270 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Option)(o)[0]  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CmdReader)  #270 (line in Coconut source)
            title = _coconut.fields_of(CmdReader)(_coconut_case_item_0)[0]  #270 (line in Coconut source)
            commands = _coconut.fields_of(CmdReader)(_coconut_case_item_0)[1]  #270 (line in Coconut source)
            return [(title,  #272 (line in Coconut source)
                    tabulate(  #273 (line in Coconut source)
                        prefs.prefTabulateFill, [  #274 (line in Coconut source)
                            (pretty(name), align(extractChunk(sub.infoProgDesc)))  #276 (line in Coconut source)
                            for name, sub in commands])),]  #277 (line in Coconut source)
# (so that the commands without a title come first when there are other options)
        return [(None, noChunk),]  #283 (line in Coconut source)


else:  #268 (line in Coconut source)
    @_coconut_match_params('2 prefs, o', {"prefs": 'ParserPrefs', "o": 'Option', "return": 'T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]'})  #268 (line in Coconut source)
    def _commands(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_2:  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Option):  #270 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Option, 'Option', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #270 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #270 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, CmdReader):  #270 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, CmdReader, 'CmdReader', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #270 (line in Coconut source)
                                _coconut_match_set_name_title = _coconut_match_temp_13[0]  #270 (line in Coconut source)
                                _coconut_match_set_name_commands = _coconut_match_temp_13[1]  #270 (line in Coconut source)
                                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                    _coconut_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #270 (line in Coconut source)
                title = _coconut_match_set_name_title  #270 (line in Coconut source)
                commands = _coconut_match_set_name_commands  #270 (line in Coconut source)

                return [(title,  #272 (line in Coconut source)
                        tabulate(  #273 (line in Coconut source)
                            prefs.prefTabulateFill, [  #274 (line in Coconut source)
                                (pretty(name), align(extractChunk(sub.infoProgDesc)))  #276 (line in Coconut source)
                                for name, sub in commands])),]  #277 (line in Coconut source)


        if not _coconut_match_check_2:  #283 (line in Coconut source)
            if _coconut_match_args_len == 2:  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_match_check_2:  #283 (line in Coconut source)

                return [(None, noChunk),]  #283 (line in Coconut source)



        if _coconut_match_check_2 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _commands:', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)




def cmdDesc(prefs: ParserPrefs, p: Parser) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]:  #286 (line in Coconut source)
    """
    cmdDesc :: ParserPrefs -> Parser a -> [(Maybe String, Chunk Doc)]
    -- the title and the commands of each group of them
    """  #290 (line in Coconut source)
    return (  #291 (line in Coconut source)
        (list)(  #294 (line in Coconut source)
        (flatten)(  #293 (line in Coconut source)
        mapParser(lambda _, o: _commands(prefs, o), p))))  #292 (line in Coconut source)


# Parts of the help:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdDesc)  #286 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def errorHelp(chunk: Chunk[Doc]) -> ParserHelp:  #301 (line in Coconut source)
    """
    errorHelp :: Chunk Doc -> ParserHelp
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpError=chunk)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorHelp)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def suggestionsHelp(chunk: Chunk[Doc]) -> ParserHelp:  #308 (line in Coconut source)
    """
    suggestionsHelp :: Chunk Doc -> ParserHelp
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpSuggestions=chunk)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suggestionsHelp)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def headerHelp(chunk: Chunk[Doc]) -> ParserHelp:  #315 (line in Coconut source)
    """
    headerHelp :: Chunk Doc -> ParserHelp
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpHeader=chunk)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerHelp)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def usageHelp(chunk: Chunk[Doc]) -> ParserHelp:  #322 (line in Coconut source)
    """
    usageHelp :: Chunk Doc -> ParserHelp
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpUsage=chunk)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usageHelp)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def descriptionHelp(chunk: Chunk[Doc]) -> ParserHelp:  #329 (line in Coconut source)
    """
    descriptionHelp :: Chunk Doc -> ParserHelp
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpDescription=chunk)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descriptionHelp)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def bodyHelp(chunk: Chunk[Doc]) -> ParserHelp:  #336 (line in Coconut source)
    """
    bodyHelp :: Chunk Doc -> ParserHelp
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpBody=chunk)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyHelp)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def globalsHelp(chunk: Chunk[Doc]) -> ParserHelp:  #343 (line in Coconut source)
    """
    globalsHelp :: Chunk Doc -> ParserHelp
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpGlobals=chunk)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globalsHelp)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def footerHelp(chunk: Chunk[Doc]) -> ParserHelp:  #350 (line in Coconut source)
    """
    footerHelp :: Chunk Doc -> ParserHelp
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpFooter=chunk)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footerHelp)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def parserHelp(prefs: ParserPrefs, p: Parser) -> ParserHelp:  #357 (line in Coconut source)
    """
    parserHelp :: ParserPrefs -> Parser a -> ParserHelp
    -- the options and commands
    """  #361 (line in Coconut source)
    _coconut_where_commands_0 = [  #363 (line in Coconut source)
        fmap((_coconut_partial(above, pretty(("Available commands:" if title is None else title)))), vcatChunks(tables))  #364 (line in Coconut source)
        for title, tables in collectby(_coconut.operator.itemgetter((0)), cmdDesc(prefs, p), _coconut.operator.itemgetter((1))).items()]  #365 (line in Coconut source)


    return _coconut_tail_call_of(bodyHelp)(vsepChunks([fullDesc(prefs, p), *_coconut_where_commands_0]))  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserHelp)  #357 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def parserGlobals(prefs: ParserPrefs, p: Parser) -> ParserHelp:  #369 (line in Coconut source)
    """
    parserGlobals :: ParserPrefs -> Parser a -> ParserHelp
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(globalsHelp)(globalDesc(prefs, p))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserGlobals)  #369 (line in Coconut source)


__all__ = [  #376 (line in Coconut source)
    "cmdDesc",  #377 (line in Coconut source)
    "briefDesc",  #378 (line in Coconut source)
    "missingDesc",  #379 (line in Coconut source)
    "fullDesc",  #380 (line in Coconut source)
    "globalDesc",  #381 (line in Coconut source)
    "ParserHelp",  #382 (line in Coconut source)
    "errorHelp",  #383 (line in Coconut source)
    "suggestionsHelp",  #384 (line in Coconut source)
    "headerHelp",  #385 (line in Coconut source)
    "usageHelp",  #386 (line in Coconut source)
    "descriptionHelp",  #387 (line in Coconut source)
    "bodyHelp",  #388 (line in Coconut source)
    "globalsHelp",  #389 (line in Coconut source)
    "footerHelp",  #390 (line in Coconut source)
    "parserHelp",  #391 (line in Coconut source)
    "parserUsage",  #392 (line in Coconut source)
    "parserGlobals"]  #393 (line in Coconut source)
