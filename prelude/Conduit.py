#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x42569448

# Compiled with Coconut version 3.4.0-post_dev16
# This file was compiled from ../prelude-source/Conduit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Conduit: all of the conduit package in one module, with names that can be
imported together. The combinators whose names are also Coconut's or the
Prelude's end in a C here, or in CE if they work on the elements of chunks:

    from prelude.Conduit import *
    from prelude.Conduit import operator .|

    runConduitPure(yieldMany([1, 2, 3]) .| mapC((.*2)) .| sumC) == 12

prelude.Data.Conduit explains how conduits work, and
prelude.Data.Conduit.Combinators has these with their original names.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from prelude.Control.Monad.Trans.Resource import ResourceT  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import liftResourceT  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import register  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Acquire import Acquire  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Acquire import allocateAcquire  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Acquire import mkAcquire  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Acquire import mkAcquireType  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Acquire import with_  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Acquire import withAcquire  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Conduit import ConduitM  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Source  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Conduit  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Sink  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Producer  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Consumer  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import lift  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import liftIO  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Chunk  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Flush_  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import await_  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import leftover  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import runConduit  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import runConduitPure  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import yield_  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import yieldM  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import toProducer  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import toConsumer  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import bracketP  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuse  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import connect  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuseBothMaybe  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuseBoth  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuseUpstream  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuseReturnLeftovers  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import fuseLeftovers  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import SealedConduitT  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import sealConduitT  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import unsealConduitT  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import connectResumeConduit  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import connectResume  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import transPipe  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import mapOutput  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import mapOutputMaybe  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import mapInput  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import mapInputM  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import catchC  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import handleC  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import tryC  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import zipSources  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import zipSourcesApp  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import zipConduitApp  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import zipSinks  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import ZipSource  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import ZipSink  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import ZipConduit  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import sequenceSources  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import sequenceSinks  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import sequenceConduits  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import mergeSource  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import passthroughSink  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import sourceToList  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import Flush  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U3d_U24_U3d  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U3d  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U3d_U24  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U24  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U24_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U24_U2b_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U3d_U24_U24_U2b_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U24_U2b_U2d  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U24_U3d_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U3d_U24_U24_U2b  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U3d_U24_U24_U2b_U2d  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Conduit.Lift import runStateC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import evalStateC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execStateC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import stateC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runReaderC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import readerC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runWriterC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execWriterC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import writerC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runRWSC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import evalRWSC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execRWSC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import rwsC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runMaybeC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import maybeC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runExceptC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import exceptC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import catchExceptC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runCatchC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import catchCatchC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import stateLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runStateLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import evalStateLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execStateLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import writerLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runWriterLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execWriterLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import rwsLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import runRWSLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import evalRWSLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Lift import execRWSLC  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceLazy  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceFileBS  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceHandle  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceHandleUnsafe  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceIOHandle  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSourceFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceDirectory  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceDirectoryDeep  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkLazy  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkVector  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkVectorN  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkLazyBuilder  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkNull  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import awaitNonNull  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkFileCautious  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkTempFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkSystemTempFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkFileBS  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandle  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkIOHandle  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFile  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFileBuilder  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import withSinkFileCautious  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandleBuilder  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkHandleFlush  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import conduitVector  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import builderToByteString  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import unsafeBuilderToByteString  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import builderToByteStringFlush  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapAccumS  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peekForever  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peekForeverE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import unfold as unfoldC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import enumFromTo as enumFromToC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import iterate as iterateC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import repeat as repeatC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import replicate as replicateC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import repeatM as repeatMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import repeatWhileM as repeatWhileMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import replicateM as replicateMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import stdin as stdinC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import drop as dropC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import dropE as dropCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import dropWhile as dropWhileC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import dropWhileE as dropWhileCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import fold as foldC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldE as foldCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldl as foldlC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldlE as foldlCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMap as foldMapC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMapE as foldMapCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import all as allC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import allE as allCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import any as anyC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import anyE as anyCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import and_ as andC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import andE as andCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import or_ as orC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import orE as orCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import asum as asumC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import elem as elemC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import elemE as elemCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import notElem as notElemC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import notElemE as notElemCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import head as headC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import headDef as headDefC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import headE as headCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peek as peekC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peekE as peekCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import last as lastC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lastDef as lastDefC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lastE as lastCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import length as lengthC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lengthE as lengthCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lengthIf as lengthIfC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lengthIfE as lengthIfCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import maximum as maximumC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import maximumE as maximumCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import minimum as minimumC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import minimumE as minimumCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import null as nullC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import nullE as nullCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sum as sumC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sumE as sumCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import product as productC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import productE as productCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import find as findC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapM_ as mapM_C  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapM_E as mapM_CE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldM as foldMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldME as foldMCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMapM as foldMapMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMapME as foldMapMCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import print as printC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import stdout as stdoutC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import stderr as stderrC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import map as mapC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapE as mapCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import omapE as omapCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMap as concatMapC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapE as concatMapCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import take as takeC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import takeE as takeCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import takeWhile as takeWhileC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import takeWhileE as takeWhileCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import takeExactly as takeExactlyC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import takeExactlyE as takeExactlyCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concat as concatC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import filter as filterC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import filterE as filterCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapWhile as mapWhileC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import scanl as scanlC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapAccumWhile as mapAccumWhileC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapAccum as concatMapAccumC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import intersperse as intersperseC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import slidingWindow as slidingWindowC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import chunksOfE as chunksOfCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import chunksOfExactlyE as chunksOfExactlyCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapM as mapMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapME as mapMCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import omapME as omapMCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapM as concatMapMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import filterM as filterMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import filterME as filterMCE  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import iterM as iterMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import scanlM as scanlMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapAccumWhileM as mapAccumWhileMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapAccumM as concatMapAccumMC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import encodeUtf8 as encodeUtf8C  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import decodeUtf8 as decodeUtf8C  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import decodeUtf8Lenient as decodeUtf8LenientC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import line as lineC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import lineAscii as lineAsciiC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import unlines as unlinesC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import unlinesAscii as unlinesAsciiC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import linesUnbounded as linesUnboundedC  # NOQA (re-exported)  #120 (line in Coconut source)
from prelude.Data.Conduit.Combinators import linesUnboundedAscii as linesUnboundedAsciiC  # NOQA (re-exported)  #120 (line in Coconut source)


__all__ = ["ResourceT", "allocate", "liftResourceT", "register", "release", "runResourceT", "Acquire", "allocateAcquire", "mkAcquire", "mkAcquireType", "with_", "withAcquire", "ConduitM", "Source", "Conduit", "Sink", "Producer", "Consumer", "lift", "liftIO", "Chunk", "Flush_", "await_", "leftover", "ConduitT", "runConduit", "runConduitPure", "runConduitRes", "yield_", "yieldM", "awaitForever", "toProducer", "toConsumer", "bracketP", "fuse", "connect", "fuseBothMaybe", "fuseBoth", "fuseUpstream", "fuseReturnLeftovers", "fuseLeftovers", "SealedConduitT", "sealConduitT", "unsealConduitT", "connectResumeConduit", "connectResume", "transPipe", "mapOutput", "mapOutputMaybe", "mapInput", "mapInputM", "catchC", "handleC", "tryC", "zipSources", "zipSourcesApp", "zipConduitApp", "zipSinks", "ZipSource", "ZipSink", "ZipConduit", "sequenceSources", "sequenceSinks", "sequenceConduits", "mergeSource", "passthroughSink", "sourceToList", "Flush", "runStateC", "evalStateC", "execStateC", "stateC", "runReaderC", "readerC", "runWriterC", "execWriterC", "writerC", "runRWSC", "evalRWSC", "execRWSC", "rwsC", "runMaybeC", "maybeC", "runExceptC", "exceptC", "catchExceptC", "runCatchC", "catchCatchC", "stateLC", "runStateLC", "evalStateLC", "execStateLC", "writerLC", "runWriterLC", "execWriterLC", "rwsLC", "runRWSLC", "evalRWSLC", "execRWSLC", "yieldMany", "sourceLazy", "sourceFile", "sourceFileBS", "sourceHandle", "sourceHandleUnsafe", "sourceIOHandle", "withSourceFile", "sourceDirectory", "sourceDirectoryDeep", "sinkLazy", "sinkList", "sinkVector", "sinkVectorN", "sinkLazyBuilder", "sinkNull", "awaitNonNull", "sinkFile", "sinkFileCautious", "sinkTempFile", "sinkSystemTempFile", "sinkFileBS", "sinkHandle", "sinkIOHandle", "withSinkFile", "withSinkFileBuilder", "withSinkFileCautious", "sinkHandleBuilder", "sinkHandleFlush", "conduitVector", "builderToByteString", "unsafeBuilderToByteString", "builderToByteStringFlush", "mapAccumS", "peekForever", "peekForeverE", "unfoldC", "enumFromToC", "iterateC", "repeatC", "replicateC", "repeatMC", "repeatWhileMC", "replicateMC", "stdinC", "dropC", "dropCE", "dropWhileC", "dropWhileCE", "foldC", "foldCE", "foldlC", "foldlCE", "foldMapC", "foldMapCE", "allC", "allCE", "anyC", "anyCE", "andC", "andCE", "orC", "orCE", "asumC", "elemC", "elemCE", "notElemC", "notElemCE", "headC", "headDefC", "headCE", "peekC", "peekCE", "lastC", "lastDefC", "lastCE", "lengthC", "lengthCE", "lengthIfC", "lengthIfCE", "maximumC", "maximumCE", "minimumC", "minimumCE", "nullC", "nullCE", "sumC", "sumCE", "productC", "productCE", "findC", "mapM_C", "mapM_CE", "foldMC", "foldMCE", "foldMapMC", "foldMapMCE", "printC", "stdoutC", "stderrC", "mapC", "mapCE", "omapCE", "concatMapC", "concatMapCE", "takeC", "takeCE", "takeWhileC", "takeWhileCE", "takeExactlyC", "takeExactlyCE", "concatC", "filterC", "filterCE", "mapWhileC", "scanlC", "mapAccumWhileC", "concatMapAccumC", "intersperseC", "slidingWindowC", "chunksOfCE", "chunksOfExactlyCE", "mapMC", "mapMCE", "omapMCE", "concatMapMC", "filterMC", "filterMCE", "iterMC", "scanlMC", "mapAccumWhileMC", "concatMapAccumMC", "encodeUtf8C", "decodeUtf8C", "decodeUtf8LenientC", "lineC", "lineAsciiC", "unlinesC", "unlinesAsciiC", "linesUnboundedC", "linesUnboundedAsciiC", "_coconut_op_U2e_U7c", "_coconut_op_U3d_U24_U3d", "_coconut_op_U24_U3d", "_coconut_op_U3d_U24", "_coconut_op_U24_U24", "_coconut_op_U24_U24_U2b", "_coconut_op_U24_U24_U2b_U2b", "_coconut_op_U3d_U24_U24_U2b_U2b", "_coconut_op_U24_U24_U2b_U2d", "_coconut_op_U24_U3d_U2b", "_coconut_op_U3d_U24_U24_U2b", "_coconut_op_U3d_U24_U24_U2b_U2d"]  #265 (line in Coconut source)
