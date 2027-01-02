#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbc0774c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/StateMachine/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine: tests of things that have a state, by one thread or several
at once (the quickcheck-state-machine package).

A StateMachine says what a model of something is: what commands there are, how
each one changes the model, and what has to be true of what it gives. Commands
are made at random, run, and compared with the model:

    from prelude import nothing, pure
    from prelude.Test.QuickCheck import elements, quickCheck
    from prelude.Test.QuickCheck.Monadic import monadicIO
    from prelude.Test.StateMachine import *

    items = []

    def semantics(cmd) = pure(items.append("x") if cmd == "push" else len(items))

    sm = StateMachine(
        initModel=0,
        transition=(n, cmd, resp) => n + 1 if cmd == "push" else n,
        precondition=(n, cmd) => True,
        postcondition=(n, cmd, resp) => cmd == "push" or (resp .== n),
        generator=n => elements(["push", "size"]),
        semantics=semantics,
        mock=(n, cmd) => pure(None if cmd == "push" else n),
        cleanup=n => pure(items.clear()),
    )

    def prop_size(cmds) = monadicIO(runCommands(sm, cmds).__bind__(
        def ((hist, model, reason)) => prettyCommands(sm, hist, isOK(reason))
    ))

    quickCheck(forAllCommands(sm, nothing, prop_size))

With forAllParallelCommands and runParallelCommands, the commands are done by two threads at once,
which finds races. A command that makes something that later ones use (such as a
file's handle) gives a Reference to it, which mock makes with genSym.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import prelude.Test.StateMachine.Logic as _Logic  #40 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.StateMachine.Logic")  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Test.StateMachine.Logic import *  # NOQA (re-exported)  #41 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3d_U3d  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U2f_U3d  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3c  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3c_U3d  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3e  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3e_U3d  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U2f_U2f  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U26_U26  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U7c_U7c  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Logic import _coconut_op_U2e_U3d_U3e  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import forAllParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import forAllNParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import forAllParallelCommandsNTimes  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import forAllNParallelCommandsNTimes  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import runNParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import runParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import runParallelCommands_  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import runNParallelCommands_  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import prettyNParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import prettyParallelCommands  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import checkCommandNamesParallel  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import coverCommandNamesParallel  #46 (line in Coconut source)
from prelude.Test.StateMachine.Parallel import commandNamesParallel  #46 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import forAllCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import existsCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import generateCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import runCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import runCommands_  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import prettyCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import prettyCommands_  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import checkCommandNames  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import coverCommandNames  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import commandNames  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import commandNamesInOrder  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import saveCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import runSavedCommands  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import showLabelledExamples  #53 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import showLabelledExamples_  #53 (line in Coconut source)
from prelude.Test.StateMachine.Types import StateMachine  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Commands  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import ParallelCommands  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import noCleanup  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Concrete  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Symbolic  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Reference  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import concrete  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import reference  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Opaque  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import opaque  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Reason  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import Ok  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import PreconditionFailed  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import PostconditionFailed  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import InvariantBroken  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import ExceptionThrown  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import MockSemanticsMismatch  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import isOK  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import GenSym  #59 (line in Coconut source)
from prelude.Test.StateMachine.Types import genSym  #59 (line in Coconut source)

__all__ = [  #66 (line in Coconut source)
    "StateMachine",  #67 (line in Coconut source)
    "Commands",  #68 (line in Coconut source)
    "ParallelCommands",  #69 (line in Coconut source)
    "noCleanup",  #70 (line in Coconut source)
    "Concrete",  #71 (line in Coconut source)
    "Symbolic",  #72 (line in Coconut source)
    "Reference",  #73 (line in Coconut source)
    "concrete",  #74 (line in Coconut source)
    "reference",  #75 (line in Coconut source)
    "Opaque",  #76 (line in Coconut source)
    "opaque",  #77 (line in Coconut source)
    "Reason",  #78 (line in Coconut source)
    "Ok",  #79 (line in Coconut source)
    "PreconditionFailed",  #80 (line in Coconut source)
    "PostconditionFailed",  #81 (line in Coconut source)
    "InvariantBroken",  #82 (line in Coconut source)
    "ExceptionThrown",  #83 (line in Coconut source)
    "MockSemanticsMismatch",  #84 (line in Coconut source)
    "isOK",  #85 (line in Coconut source)
    "GenSym",  #86 (line in Coconut source)
    "genSym",  #87 (line in Coconut source)
    "forAllCommands",  #88 (line in Coconut source)
    "existsCommands",  #89 (line in Coconut source)
    "generateCommands",  #90 (line in Coconut source)
    "runCommands",  #91 (line in Coconut source)
    "runCommands_",  #92 (line in Coconut source)
    "prettyCommands",  #93 (line in Coconut source)
    "prettyCommands_",  #94 (line in Coconut source)
    "checkCommandNames",  #95 (line in Coconut source)
    "coverCommandNames",  #96 (line in Coconut source)
    "commandNames",  #97 (line in Coconut source)
    "commandNamesInOrder",  #98 (line in Coconut source)
    "saveCommands",  #99 (line in Coconut source)
    "runSavedCommands",  #100 (line in Coconut source)
    "showLabelledExamples",  #101 (line in Coconut source)
    "showLabelledExamples_",  #102 (line in Coconut source)
    "forAllParallelCommands",  #103 (line in Coconut source)
    "forAllNParallelCommands",  #104 (line in Coconut source)
    "forAllParallelCommandsNTimes",  #105 (line in Coconut source)
    "forAllNParallelCommandsNTimes",  #106 (line in Coconut source)
    "runNParallelCommands",  #107 (line in Coconut source)
    "runParallelCommands",  #108 (line in Coconut source)
    "runParallelCommands_",  #109 (line in Coconut source)
    "runNParallelCommands_",  #110 (line in Coconut source)
    "prettyNParallelCommands",  #111 (line in Coconut source)
    "prettyParallelCommands",  #112 (line in Coconut source)
    "checkCommandNamesParallel",  #113 (line in Coconut source)
    "coverCommandNamesParallel",  #114 (line in Coconut source)
    "commandNamesParallel"]  #115 (line in Coconut source)
__all__.extend(_Logic.__all__)  # NOQA (re-exported; pyright reads this form)  #117 (line in Coconut source)
