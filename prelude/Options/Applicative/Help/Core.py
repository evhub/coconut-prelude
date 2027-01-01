#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd520cbfe

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
    _coconut_where_props_0 = o.optProps  #82 (line in Coconut source)
    _coconut_where_names_0 = _names(o)  #83 (line in Coconut source)
    _coconut_where_meta_0 = stringChunk(_coconut_where_props_0.propMetaVar)  #84 (line in Coconut source)
    _coconut_where_shown_0 = stringChunk(separator.join(_coconut_where_names_0))  #85 (line in Coconut source)
    _coconut_where_equals_0 = (  #86 (line in Coconut source)
        prefs.prefHelpLongEquals  #87 (line in Coconut source)
        and not isEmpty(_coconut_where_meta_0)  #88 (line in Coconut source)
        and bool(_coconut_where_names_0) and  #89 (line in Coconut source)
        _coconut_where_names_0[-1].startswith("--"))  #90 (line in Coconut source)
    _coconut_where_desc_0 = (  #92 (line in Coconut source)
        _coconut_where_shown_0.__mappend__(stringChunk("=")).__mappend__(_coconut_where_meta_0) if _coconut_where_equals_0 else (_coconut_op_U3c_U3c_U2b_U3e_U3e)(_coconut_where_shown_0, _coconut_where_meta_0))  #93 (line in Coconut source)


    # The usage line:


    return (  #73 (line in Coconut source)
        noChunk  #74 (line in Coconut source)
        if only_global  #75 (line in Coconut source)
        and not _coconut_where_props_0.propShowGlobal  #76 (line in Coconut source)
        or (isinstance)(_coconut_where_props_0.propVisibility, Hidden)  #77 (line in Coconut source)
        and not show_hidden  #78 (line in Coconut source)
        else fmap((ident if (__coconut_none_coalesce_0__ := _coconut_where_props_0.propDescMod) is None else __coconut_none_coalesce_0__), _coconut_where_desc_0),  #79 (line in Coconut source)
        min(len(_coconut_where_names_0), _ALWAYS))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #65 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _wrap(limit: int, desc: _Desc) -> Chunk[Doc]:  #102 (line in Coconut source)
    """A description, in parentheses if it needs them more than limit."""  #103 (line in Coconut source)
    _coconut_where_chunk_0, _coconut_where_needs_0 = desc  #105 (line in Coconut source)


    if _coconut_where_needs_0 > limit:  #104 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(parens, _coconut_where_chunk_0)  #104 (line in Coconut source)
    return _coconut_where_chunk_0  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #102 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    def _alternatives(descs: T.List[_Desc]) -> _Desc:  #108 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((descs,)))  #110 (line in Coconut source)
        if _coconut.isinstance(descs, _coconut.abc.Sequence) and _coconut.len(descs) == 1:  #110 (line in Coconut source)
            desc = descs[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return desc  #110 (line in Coconut source)
        return (  #111 (line in Coconut source)
            reduce(_coconut_partial(chunked, altSep), map(_coconut_partial(_wrap, _MAYBE), descs), noChunk), _ALWAYS)  #112 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_match_params('0 descs', {"descs": 'T.List[_Desc]', "return": '_Desc'})  #108 (line in Coconut source)
    def _alternatives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #110 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #110 (line in Coconut source)
                    _coconut_match_set_name_desc = _coconut_match_temp_0[0]  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                desc = _coconut_match_set_name_desc  #110 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([desc])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return desc  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("descs" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("descs")  #111 (line in Coconut source)
                _coconut_match_set_name_descs = _coconut_match_temp_1  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                descs = _coconut_match_set_name_descs  #111 (line in Coconut source)

                return (reduce(_coconut_partial(chunked, altSep), map(_coconut_partial(_wrap, _MAYBE), descs), noChunk), _ALWAYS)  #112 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alternatives', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    def _fold(prefs: ParserPrefs, tree: OptTree) -> _Desc:  #116 (line in Coconut source)
        """The usage of a tree of described options."""  #116 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #116 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(MultNode, 1)[0] or MultNode) or _coconut.isinstance(tree, _coconut.unhandled_data_type(AltNode, 2)[0] or AltNode) or _coconut.isinstance(tree, _coconut.unhandled_data_type(BindNode, 1)[0] or BindNode):  #116 (line in Coconut source)
                pass  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #116 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MultNode, 'MultNode', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, AltNode, 'AltNode', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, BindNode, 'BindNode', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #119 (line in Coconut source)
            desc = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(tree))[0]  #119 (line in Coconut source)
            return desc  #119 (line in Coconut source)
        if _coconut.isinstance(tree, MultNode):  #120 (line in Coconut source)
            _coconut_case_trees_0 = _coconut.data_fields_tuple(_coconut.fields_of(MultNode)(tree))[0]  #120 (line in Coconut source)
            return (reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(_coconut_base_compose(_coconut_partial(_fold, prefs), (_coconut_partial(_wrap, _MAYBE), 0, False)), _coconut_case_trees_0), noChunk),  #121 (line in Coconut source)
                _NEVER if len(_coconut_case_trees_0) == 1 else _MAYBE)  #122 (line in Coconut source)
        if _coconut.isinstance(tree, AltNode):  #124 (line in Coconut source)
            optional = _coconut.data_fields_tuple(_coconut.fields_of(AltNode)(tree))[0]  #124 (line in Coconut source)
            _coconut_case_trees_1 = _coconut.data_fields_tuple(_coconut.fields_of(AltNode)(tree))[1]  #124 (line in Coconut source)
            _coconut_where_desc_1 = _alternatives(  #131 (line in Coconut source)
                [d for d in map(_coconut_partial(_fold, prefs), _coconut_case_trees_1) if not isEmpty(d[0])])  #132 (line in Coconut source)
            return (fmap(  #125 (line in Coconut source)
                    groupOrNestLine,  #126 (line in Coconut source)
                    fmap(brackets, _coconut_where_desc_1[0]) if optional else _wrap(_MAYBE, _coconut_where_desc_1)),  #127 (line in Coconut source)
                _NEVER)  #129 (line in Coconut source)

        if _coconut.isinstance(tree, BindNode):  #134 (line in Coconut source)
            _coconut_case_tree_0 = _coconut.data_fields_tuple(_coconut.fields_of(BindNode)(tree))[0]  #134 (line in Coconut source)
            _coconut_where_rendered_0 = _wrap(_NEVER, _fold(prefs, _coconut_case_tree_0))  #136 (line in Coconut source)


            return ((bind)(_coconut_where_rendered_0, (lambda r: Chunk(Just(r + prefs.prefMultiSuffix)))), _NEVER)  #135 (line in Coconut source)

        raise _coconut.NotImplementedError  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_match_params('2 prefs, tree', {"prefs": 'ParserPrefs', "tree": 'OptTree', "return": '_Desc'})  #116 (line in Coconut source)
    def _fold(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """The usage of a tree of described options."""  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #119 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_desc = _coconut_match_temp_3[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #119 (line in Coconut source)
                        _coconut_match_check_1 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Leaf, 'Leaf', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                desc = _coconut_match_set_name_desc  #119 (line in Coconut source)

                return desc  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MultNode if TYPE_CHECKING or _coconut_type(MultNode) is _coconut_type else _coconut_checkable(MultNode)):  #120 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MultNode, 'MultNode', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_5[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, MultNode, 'MultNode', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #120 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #120 (line in Coconut source)

                return (reduce((_coconut_op_U3c_U3c_U2f_U3e_U3e), map(_coconut_base_compose(_coconut_partial(_fold, prefs), (_coconut_partial(_wrap, _MAYBE), 0, False)), trees), noChunk),  #121 (line in Coconut source)
                    _NEVER if len(trees) == 1 else _MAYBE)  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, AltNode if TYPE_CHECKING or _coconut_type(AltNode) is _coconut_type else _coconut_checkable(AltNode)):  #124 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, AltNode, 'AltNode', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_optional = _coconut_match_temp_7[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_7[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #124 (line in Coconut source)
                        _coconut_match_check_1 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, AltNode, 'AltNode', 2, ())  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #124 (line in Coconut source)
                optional = _coconut_match_set_name_optional  #124 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #124 (line in Coconut source)

                _coconut_where_desc_1 = _alternatives(  #131 (line in Coconut source)
                    [d for d in map(_coconut_partial(_fold, prefs), trees) if not isEmpty(d[0])])  #132 (line in Coconut source)
                return (fmap(  #125 (line in Coconut source)
                        groupOrNestLine,  #126 (line in Coconut source)
                        fmap(brackets, _coconut_where_desc_1[0]) if optional else _wrap(_MAYBE, _coconut_where_desc_1)),  #127 (line in Coconut source)
                    _NEVER)  #129 (line in Coconut source)


        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, BindNode if TYPE_CHECKING or _coconut_type(BindNode) is _coconut_type else _coconut_checkable(BindNode)):  #134 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BindNode, 'BindNode', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_9[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #134 (line in Coconut source)
                        _coconut_match_check_1 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, BindNode, 'BindNode', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #134 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #134 (line in Coconut source)

                _coconut_where_rendered_0 = _wrap(_NEVER, _fold(prefs, tree))  #136 (line in Coconut source)


                return ((bind)(_coconut_where_rendered_0, (lambda r: Chunk(Just(r + prefs.prefMultiSuffix)))), _NEVER)  #135 (line in Coconut source)


        if not _coconut_match_check_1:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #116 (line in Coconut source)




@_coconut_tco  #139 (line in Coconut source)
def _usage(prefs: ParserPrefs, p: Parser, among: _coconut.typing.Callable[[OptTree], OptTree]) -> Chunk[Doc]:  #139 (line in Coconut source)
    return _coconut_tail_call_of((_wrap))(_MAYBE,  #143 (line in Coconut source)
        (_fold)(prefs,  #142 (line in Coconut source)
        (among)(  #141 (line in Coconut source)
        treeMapParser(lambda _, o: _describe(prefs, "|", False, False, o), p))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_usage)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def briefDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #147 (line in Coconut source)
    """
    briefDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the options in the usage line
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_usage)(prefs, p, ident)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(briefDesc)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def missingDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #155 (line in Coconut source)
    """
    missingDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- only what's required
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_usage)(prefs, p, filterOptional)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingDesc)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def parserUsage(prefs: ParserPrefs, p: Parser, progn: str) -> Doc:  #163 (line in Coconut source)
    """
    parserUsage :: ParserPrefs -> Parser a -> String -> Doc
    """  #166 (line in Coconut source)
    _coconut_where_brief_0 = briefDesc(prefs, p)  #177 (line in Coconut source)


    # The list of options:


    return _coconut_tail_call_of(group)(  #167 (line in Coconut source)
        hsep(  #168 (line in Coconut source)
            ["Usage:", progn]  #169 (line in Coconut source)
            + ([]  #170 (line in Coconut source)
                if isEmpty(_coconut_where_brief_0)  #172 (line in Coconut source)
                else [hangAtIfOver(9, prefs.prefBriefHangPoint, extractChunk(_coconut_where_brief_0)),])))  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserUsage)  #163 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[T.Tuple[str, ...], (_coconut.typing.Tuple[Doc, Doc])])')  # type: _coconut.typing.TypeAlias  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[T.Tuple[str, ...], (_coconut.typing.Tuple[Doc, Doc])])', _coconut.globals())  #183 (line in Coconut source)



def _option_row(prefs: ParserPrefs, only_global: bool, o: Option) -> T.List[_Row]:  #186 (line in Coconut source)
    """An option's group, and its line in the list, if it has any help."""  #187 (line in Coconut source)
    _coconut_where_props_1 = o.optProps  #197 (line in Coconut source)
    _coconut_where_name_0, _coconut_where___0 = _describe(prefs, ",", True, only_global, o)  #198 (line in Coconut source)
    _coconut_where_default_0 = (  #199 (line in Coconut source)
        noChunk  #200 (line in Coconut source)
        if _coconut_where_props_1.propShowDefault is None  #201 (line in Coconut source)
        else stringChunk(f"(default: {_coconut_where_props_1.propShowDefault})"))  #202 (line in Coconut source)


    return ([] if  #188 (line in Coconut source)
        isEmpty(_coconut_where_name_0) or isEmpty(_coconut_where_props_1.propHelp)  #189 (line in Coconut source)
        else [(  #190 (line in Coconut source)
                _coconut_where_props_1.propGroup,  #192 (line in Coconut source)
                (extractChunk(_coconut_where_name_0), align(extractChunk((_coconut_op_U3c_U3c_U2f_U3e_U3e)(_coconut_where_props_1.propHelp, _coconut_where_default_0))))),])  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_row)  #186 (line in Coconut source)


def _level(groups: T.Tuple[str, ...]) -> int:  #206 (line in Coconut source)
    return max(0, len(groups) - 1)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_level)  #206 (line in Coconut source)


def _titled(  #209 (line in Coconut source)
    default: str,  #210 (line in Coconut source)
    printed_and_docs: (_coconut.typing.Tuple[T.FrozenSet[str], T.Tuple[Chunk[Doc], ...]]),  #211 (line in Coconut source)
    entry: (_coconut.typing.Tuple[T.Tuple[str, ...], Chunk[Doc]])) -> (  #212 (line in Coconut source)
    _coconut.typing.Tuple[T.FrozenSet[str], T.Tuple[Chunk[Doc], ...]]):  #213 (line in Coconut source)
    """
    Adds a group of options, with its title and those of the groups that it's
    in that haven't been printed yet:

    Outer
      --one INT      ...

    - Inner
        --two INT    ...
    """  #223 (line in Coconut source)
    _coconut_where_printed_0, _coconut_where_docs_0 = printed_and_docs  #225 (line in Coconut source)
    _coconut_where_groups_0, _coconut_where_table_0 = entry  #226 (line in Coconut source)
    *_coconut_where_outer_0, _coconut_where_title_0 = _coconut_where_groups_0 or (default,)  #227 (line in Coconut source)
    _coconut_where_parents_0 = [  #228 (line in Coconut source)
        Chunk(Just(_title(i, name)))  #229 (line in Coconut source)
        for i, name in enumerate(_coconut_where_outer_0)  #230 (line in Coconut source)
        if name not in _coconut_where_printed_0]  #231 (line in Coconut source)
    _coconut_where_own_0 = fmap(  #233 (line in Coconut source)
        lambda doc:  #234 (line in Coconut source)
            ((above)(_title(0, _coconut_where_title_0), doc) if not  #235 (line in Coconut source)
            _coconut_where_outer_0 else indent(  #236 (line in Coconut source)
                2 * (_level(_coconut_where_groups_0) - 1), (above)(pretty(f"- {_coconut_where_title_0}"), indent(2, doc))))  #237 (line in Coconut source)
        , _coconut_where_table_0)  #239 (line in Coconut source)


    return (_coconut_where_printed_0 | frozenset(_coconut_where_groups_0), _coconut_where_docs_0 + (vcatChunks([*_coconut_where_parents_0, _coconut_where_own_0]),))  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_titled)  #209 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _title(level: int, name: str) -> Doc:  #244 (line in Coconut source)
    if level:  #245 (line in Coconut source)
        return _coconut_tail_call_of(indent)(2 * (level - 1), f"- {name}")  #245 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(name)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #244 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _options_desc(only_global: bool, prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #249 (line in Coconut source)
    _coconut_where_default_1 = "Global options:" if only_global else "Available options:"  #251 (line in Coconut source)
    _coconut_where_rows_0 = (  #252 (line in Coconut source)
        (list)(  #255 (line in Coconut source)
        (flatten)(  #254 (line in Coconut source)
        mapParser(lambda _, o: _option_row(prefs, only_global, o), p))))  #253 (line in Coconut source)
    _coconut_where_deepest_0 = max((_level(groups) for groups, _ in _coconut_where_rows_0), default=0)  #257 (line in Coconut source)
    _coconut_where_tables_0 = [(  #258 (line in Coconut source)
            # (the help of every group starts in the same column)
            groups,  #261 (line in Coconut source)
            tabulate(  #262 (line in Coconut source)
                prefs.prefTabulateFill,  #263 (line in Coconut source)
                [(n, indent(2 * (_coconut_where_deepest_0 - _level(groups)), h)) for n, h in table]))  #264 (line in Coconut source)
        for groups, table in collectby(_coconut.operator.itemgetter((0)), _coconut_where_rows_0, _coconut.operator.itemgetter((1))).items()]  #267 (line in Coconut source)


    return _coconut_tail_call_of(vsepChunks)(reduce(_coconut_partial(_titled, _coconut_where_default_1), _coconut_where_tables_0, (frozenset(), ()))[1])  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options_desc)  #249 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def fullDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #271 (line in Coconut source)
    """
    fullDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the list of options
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_options_desc)(False, prefs, p)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullDesc)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def globalDesc(prefs: ParserPrefs, p: Parser) -> Chunk[Doc]:  #279 (line in Coconut source)
    """
    globalDesc :: ParserPrefs -> Parser a -> Chunk Doc
    -- the list of options, as those of a command's parent
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_options_desc)(True, prefs, p)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globalDesc)  #279 (line in Coconut source)


if TYPE_CHECKING:  #287 (line in Coconut source)
    def _commands(prefs: ParserPrefs, o: Option) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]:  #287 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Option, 'Option', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CmdReader, 'CmdReader', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        if _coconut.isinstance(o, Option) and _coconut.bool():  #289 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Option)(o))[0]  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CmdReader)  #289 (line in Coconut source)
            title = _coconut.data_fields_tuple(_coconut.fields_of(CmdReader)(_coconut_case_item_0))[0]  #289 (line in Coconut source)
            commands = _coconut.data_fields_tuple(_coconut.fields_of(CmdReader)(_coconut_case_item_0))[1]  #289 (line in Coconut source)
            return [(title,  #291 (line in Coconut source)
                    tabulate(  #292 (line in Coconut source)
                        prefs.prefTabulateFill, [  #293 (line in Coconut source)
                            (pretty(name), align(extractChunk(sub.infoProgDesc)))  #295 (line in Coconut source)
                            for name, sub in commands])),]  #296 (line in Coconut source)
        # (so that the commands without a title come first when there are other options)
        return [(None, noChunk),]  #302 (line in Coconut source)


else:  #287 (line in Coconut source)
    @_coconut_match_params('2 prefs, o', {"prefs": 'ParserPrefs', "o": 'Option', "return": 'T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]'})  #287 (line in Coconut source)
    def _commands(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        if not _coconut_match_check_2:  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #289 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Option if TYPE_CHECKING or _coconut_type(Option) is _coconut_type else _coconut_checkable(Option)):  #289 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Option, 'Option', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #289 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #289 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, CmdReader if TYPE_CHECKING or _coconut_type(CmdReader) is _coconut_type else _coconut_checkable(CmdReader)):  #289 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, CmdReader, 'CmdReader', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #289 (line in Coconut source)
                                _coconut_match_set_name_title = _coconut_match_temp_13[0]  #289 (line in Coconut source)
                                _coconut_match_set_name_commands = _coconut_match_temp_13[1]  #289 (line in Coconut source)
                                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                    _coconut_match_check_2 = True  #289 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #289 (line in Coconut source)
                                _coconut_match_check_2 = None  #289 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_12, CmdReader, 'CmdReader', 2, ())  #289 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #289 (line in Coconut source)
                        _coconut_match_check_2 = None  #289 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Option, 'Option', 2, ())  #289 (line in Coconut source)
            if _coconut_match_check_2:  #289 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #289 (line in Coconut source)
                title = _coconut_match_set_name_title  #289 (line in Coconut source)
                commands = _coconut_match_set_name_commands  #289 (line in Coconut source)

                return [(title,  #291 (line in Coconut source)
                        tabulate(  #292 (line in Coconut source)
                            prefs.prefTabulateFill, [  #293 (line in Coconut source)
                                (pretty(name), align(extractChunk(sub.infoProgDesc)))  #295 (line in Coconut source)
                                for name, sub in commands])),]  #296 (line in Coconut source)


        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 2:  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)

                return [(None, noChunk),]  #302 (line in Coconut source)



        if not _coconut_match_check_2:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _commands', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #287 (line in Coconut source)




def cmdDesc(prefs: ParserPrefs, p: Parser) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[str], Chunk[Doc]])]:  #305 (line in Coconut source)
    """
    cmdDesc :: ParserPrefs -> Parser a -> [(Maybe String, Chunk Doc)]
    -- the title and the commands of each group of them
    """  #309 (line in Coconut source)
    return (  #310 (line in Coconut source)
        (list)(  #313 (line in Coconut source)
        (flatten)(  #312 (line in Coconut source)
        mapParser(lambda _, o: _commands(prefs, o), p))))  #311 (line in Coconut source)


# Parts of the help:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdDesc)  #305 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def errorHelp(chunk: Chunk[Doc]) -> ParserHelp:  #320 (line in Coconut source)
    """
    errorHelp :: Chunk Doc -> ParserHelp
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpError=chunk)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorHelp)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def suggestionsHelp(chunk: Chunk[Doc]) -> ParserHelp:  #327 (line in Coconut source)
    """
    suggestionsHelp :: Chunk Doc -> ParserHelp
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpSuggestions=chunk)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suggestionsHelp)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def headerHelp(chunk: Chunk[Doc]) -> ParserHelp:  #334 (line in Coconut source)
    """
    headerHelp :: Chunk Doc -> ParserHelp
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpHeader=chunk)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerHelp)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def usageHelp(chunk: Chunk[Doc]) -> ParserHelp:  #341 (line in Coconut source)
    """
    usageHelp :: Chunk Doc -> ParserHelp
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpUsage=chunk)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usageHelp)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def descriptionHelp(chunk: Chunk[Doc]) -> ParserHelp:  #348 (line in Coconut source)
    """
    descriptionHelp :: Chunk Doc -> ParserHelp
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpDescription=chunk)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descriptionHelp)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def bodyHelp(chunk: Chunk[Doc]) -> ParserHelp:  #355 (line in Coconut source)
    """
    bodyHelp :: Chunk Doc -> ParserHelp
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpBody=chunk)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyHelp)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def globalsHelp(chunk: Chunk[Doc]) -> ParserHelp:  #362 (line in Coconut source)
    """
    globalsHelp :: Chunk Doc -> ParserHelp
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpGlobals=chunk)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(globalsHelp)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def footerHelp(chunk: Chunk[Doc]) -> ParserHelp:  #369 (line in Coconut source)
    """
    footerHelp :: Chunk Doc -> ParserHelp
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(ParserHelp)(helpFooter=chunk)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footerHelp)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def parserHelp(prefs: ParserPrefs, p: Parser) -> ParserHelp:  #376 (line in Coconut source)
    """
    parserHelp :: ParserPrefs -> Parser a -> ParserHelp
    -- the options and commands
    """  #380 (line in Coconut source)
    _coconut_where_commands_0 = [  #382 (line in Coconut source)
        fmap((_coconut_partial(above, pretty(("Available commands:" if title is None else title)))), vcatChunks(tables))  #383 (line in Coconut source)
        for title, tables in collectby(_coconut.operator.itemgetter((0)), cmdDesc(prefs, p), _coconut.operator.itemgetter((1))).items()]  #384 (line in Coconut source)


    return _coconut_tail_call_of(bodyHelp)(vsepChunks([fullDesc(prefs, p), *_coconut_where_commands_0]))  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserHelp)  #376 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def parserGlobals(prefs: ParserPrefs, p: Parser) -> ParserHelp:  #388 (line in Coconut source)
    """
    parserGlobals :: ParserPrefs -> Parser a -> ParserHelp
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(globalsHelp)(globalDesc(prefs, p))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserGlobals)  #388 (line in Coconut source)


__all__ = [  #395 (line in Coconut source)
    "cmdDesc",  #396 (line in Coconut source)
    "briefDesc",  #397 (line in Coconut source)
    "missingDesc",  #398 (line in Coconut source)
    "fullDesc",  #399 (line in Coconut source)
    "globalDesc",  #400 (line in Coconut source)
    "ParserHelp",  #401 (line in Coconut source)
    "errorHelp",  #402 (line in Coconut source)
    "suggestionsHelp",  #403 (line in Coconut source)
    "headerHelp",  #404 (line in Coconut source)
    "usageHelp",  #405 (line in Coconut source)
    "descriptionHelp",  #406 (line in Coconut source)
    "bodyHelp",  #407 (line in Coconut source)
    "globalsHelp",  #408 (line in Coconut source)
    "footerHelp",  #409 (line in Coconut source)
    "parserHelp",  #410 (line in Coconut source)
    "parserUsage",  #411 (line in Coconut source)
    "parserGlobals"]  #412 (line in Coconut source)
