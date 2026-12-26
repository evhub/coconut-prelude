#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf78291c5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive: inductive graphs, from Haskell's fgl package, with the
algorithms on them.

    from prelude.Data.Graph.Inductive import Gr, mkGraph, sp, topsort

    roads = mkGraph([(1, "Oslo"), (2, "Rome"), (3, "Lima")], [(1, 2, 5), (2, 3, 4), (1, 3, 20)])
    sp(1, 3, roads) == Just([1, 2, 3])
    topsort(roads) == [1, 2, 3]

See prelude.Data.Graph.Inductive.Graph for the operations on graphs,
.Basic for more of them (which this module doesn't have, as in Haskell),
.Query for the algorithms, .NodeMap for making graphs from the labels of their
nodes, and .Example for some graphs to try. The graphs in a monad, which
Haskell has for its mutable arrays, are left out.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import prelude.Data.Graph.Inductive.Graph as _Graph  #18 (line in Coconut source)
import prelude.Data.Graph.Inductive.Query as _Query  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Graph.Inductive.Graph")  # type: ignore  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import *  # type: ignore  # NOQA (re-exported)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #20 (line in Coconut source)
# (all but the NodeMap type, whose name is that of its module)
from prelude.Data.Graph.Inductive.NodeMap import NodeMapM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import new  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import fromGraph  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import memberNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import lookupNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkLookupNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNode_  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNodes  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNodes_  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkEdge  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkEdges  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapLookupNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNode_  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNodes  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNodes_  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapEdge  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapEdges  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapNode  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapNodes  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapEdge  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapEdges  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkMapGraph  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import run  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import run_  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNodeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkNodesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkEdgeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import mkEdgesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNodeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapNodesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapEdgeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import insMapEdgesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapNodeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapNodesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapEdgeM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.NodeMap import delMapEdgesM  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import UGr  # NOQA (re-exported)  #62 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Graph.Inductive.Query")  # type: ignore  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Data.Graph.Inductive.Query import *  # type: ignore  # NOQA (re-exported)  #63 (line in Coconut source)
_coconut_star_import_1.finish()  # type: ignore  # NOQA (re-exported)  #63 (line in Coconut source)


__all__ = [  #66 (line in Coconut source)
    "UGr",  #67 (line in Coconut source)
    "NodeMapM",  #68 (line in Coconut source)
    "new",  #69 (line in Coconut source)
    "fromGraph",  #70 (line in Coconut source)
    "memberNode",  #71 (line in Coconut source)
    "lookupNode",  #72 (line in Coconut source)
    "mkLookupNode",  #73 (line in Coconut source)
    "mkNode",  #74 (line in Coconut source)
    "mkNode_",  #75 (line in Coconut source)
    "mkNodes",  #76 (line in Coconut source)
    "mkNodes_",  #77 (line in Coconut source)
    "mkEdge",  #78 (line in Coconut source)
    "mkEdges",  #79 (line in Coconut source)
    "insMapLookupNode",  #80 (line in Coconut source)
    "insMapNode",  #81 (line in Coconut source)
    "insMapNode_",  #82 (line in Coconut source)
    "insMapNodes",  #83 (line in Coconut source)
    "insMapNodes_",  #84 (line in Coconut source)
    "insMapEdge",  #85 (line in Coconut source)
    "insMapEdges",  #86 (line in Coconut source)
    "delMapNode",  #87 (line in Coconut source)
    "delMapNodes",  #88 (line in Coconut source)
    "delMapEdge",  #89 (line in Coconut source)
    "delMapEdges",  #90 (line in Coconut source)
    "mkMapGraph",  #91 (line in Coconut source)
    "run",  #92 (line in Coconut source)
    "run_",  #93 (line in Coconut source)
    "mkNodeM",  #94 (line in Coconut source)
    "mkNodesM",  #95 (line in Coconut source)
    "mkEdgeM",  #96 (line in Coconut source)
    "mkEdgesM",  #97 (line in Coconut source)
    "insMapNodeM",  #98 (line in Coconut source)
    "insMapNodesM",  #99 (line in Coconut source)
    "insMapEdgeM",  #100 (line in Coconut source)
    "insMapEdgesM",  #101 (line in Coconut source)
    "delMapNodeM",  #102 (line in Coconut source)
    "delMapNodesM",  #103 (line in Coconut source)
    "delMapEdgeM",  #104 (line in Coconut source)
    "delMapEdgesM"]  #105 (line in Coconut source)
__all__.extend(_Graph.__all__)  # NOQA (re-exported; pyright reads this form)  #107 (line in Coconut source)
__all__.extend(_Query.__all__)  # NOQA (re-exported; pyright reads this form)  #108 (line in Coconut source)
