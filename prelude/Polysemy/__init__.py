#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf259b6e0

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Polysemy/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy (the polysemy package): programs whose effects are given a meaning by
interpreters, of which there can be many for each effect. An effect is a
subclass of Effect, and its operations are data types:

    class Teletype[A](Effect[A]):
        '''Talking to someone.'''

    data ReadTTY() from Teletype[str]
    data WriteTTY(line: str) from Teletype[Unit]

    @do
    async def echo() -> Sem[Unit]:
        line = await ReadTTY()
        return send(WriteTTY(line))

    case def in_io:
        type(op: ReadTTY | WriteTTY) -> Sem[T.Any]
        case(ReadTTY()) = embed(getLine)
        case(WriteTTY(line)) = embed(putStrLn(line))

    echo() |> interpret$(Teletype, in_io) |> runM   # an IO

An interpreter takes the effect (Haskell finds it from the types), then what
to do for its operations, and the program last, so that they go together with
|>. The first of them is for the innermost effect, so its state is the first to
be lost in an error:

    m |> runError |> runState$(0) |> run     # (state, Right(…) or Left(…))
    m |> runState$(0) |> runError |> run     # Right((state, …)) or Left(…)

There's no type that says which effects a program has; one that isn't
interpreted is an error when it's run. Two effects of the same class aren't told
apart by their type arguments either, so give them names with Polysemy.Tagged.
Python is strict, so Haskell's lazy interpreters, such as runLazyWriter, aren't
here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Polysemy.Embed import Embed  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Polysemy.Embed import embed  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Polysemy.Internal import Action  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import Inspector  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import bindT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import bindTSimple  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import getInitialStateT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import getInspectorT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import intercept  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import interceptH  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import liftT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import pureT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import raiseUnder  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import raise_  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import reinterpret  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import reinterpretH  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import rewrite  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import run  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import runM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import runT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import runTSimple  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import send  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import stateful  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import subsume  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Internal import transform  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Polysemy.Final import Final  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Polysemy.Final import embedFinal  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Polysemy.Final import embedToFinal  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.Polysemy.Final import runFinal  # NOQA (re-exported)  #69 (line in Coconut source)


__all__ = [  #77 (line in Coconut source)
    "Action",  #78 (line in Coconut source)
    "Effect",  #79 (line in Coconut source)
    "Embed",  #80 (line in Coconut source)
    "Inspector",  #81 (line in Coconut source)
    "Sem",  #82 (line in Coconut source)
    "bindT",  #83 (line in Coconut source)
    "bindTSimple",  #84 (line in Coconut source)
    "embed",  #85 (line in Coconut source)
    "getInitialStateT",  #86 (line in Coconut source)
    "getInspectorT",  #87 (line in Coconut source)
    "intercept",  #88 (line in Coconut source)
    "interceptH",  #89 (line in Coconut source)
    "interpret",  #90 (line in Coconut source)
    "interpretH",  #91 (line in Coconut source)
    "liftT",  #92 (line in Coconut source)
    "pureT",  #93 (line in Coconut source)
    "raiseUnder",  #94 (line in Coconut source)
    "raise_",  #95 (line in Coconut source)
    "reinterpret",  #96 (line in Coconut source)
    "reinterpretH",  #97 (line in Coconut source)
    "rewrite",  #98 (line in Coconut source)
    "run",  #99 (line in Coconut source)
    "runM",  #100 (line in Coconut source)
    "runT",  #101 (line in Coconut source)
    "runTSimple",  #102 (line in Coconut source)
    "send",  #103 (line in Coconut source)
    "stateful",  #104 (line in Coconut source)
    "subsume",  #105 (line in Coconut source)
    "transform",  #106 (line in Coconut source)
    "Final",  #107 (line in Coconut source)
    "embedFinal",  #108 (line in Coconut source)
    "embedToFinal",  #109 (line in Coconut source)
    "runFinal"]  #110 (line in Coconut source)
