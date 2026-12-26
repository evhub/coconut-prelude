#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1eee9ad

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Text/Libyaml/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Libyaml (the libyaml package): YAML as a stream of events, which is what
Data.Yaml is made from. Use this instead of it to keep what a Value doesn't
have, such as tags, anchors, and the styles of scalars, or to change a
document that you don't need as a whole:

    from prelude.Data.Conduit import runConduitRes, operator .|
    import prelude.Data.Conduit.Combinators as C
    import prelude.Text.Libyaml as Y

    runConduitRes(
        Y.decode(b"greeting: 'hi'")
        .| C.map(e => e._replace(style=Y.DoubleQuoted()) if e `isinstance` Y.EventScalar else e)
        .| Y.encode
    )
    # an IO action that returns b'"greeting": "hi"\\n'

The parser and the emitter are written in Coconut, following the C library
that Haskell's package uses, so they accept the same documents, and write them
in the same way.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import liftIO  #25 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #27 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #27 (line in Coconut source)
from prelude.base.io import IO  #28 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import FormatOptions  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import defaultFormatOptions  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import emit  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import renderAllTags  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import renderNoTags  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import renderScalarTags  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import renderUriTags  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import setTagRendering  #30 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import setWidth  #30 (line in Coconut source)
from prelude.Text.Libyaml.Parser import parse  #41 (line in Coconut source)
from prelude.Text.Libyaml.Parser import parse_marked  #41 (line in Coconut source)
from prelude.Text.Libyaml.Types import Anchor  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnchorName  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Any  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnyMapping  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnySequence  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import BlockMapping  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import BlockSequence  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import BoolTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import DoubleQuoted  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import FloatTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowMapping  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowSequence  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Folded  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import IntTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Literal  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import MapTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import MappingStyle  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import MarkedEvent  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import NoTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import NullTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Plain  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import PlainNoTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import SeqTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import SequenceStyle  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import SetTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import SingleQuoted  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import StrTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Style  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import Tag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import UriTag  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlException  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlMark  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlParseException  # NOQA (re-exported)  #42 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def decode(document: _coconut.typing.Union[bytes, str]) -> ConduitT[T.Any, Event, Unit]:  #90 (line in Coconut source)
    """
    decode :: MonadResource m => ByteString -> ConduitM i Event m ()
    -- a document's events; it raises a YamlParseException at the first thing
    --  that isn't YAML, after the events before it
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(yieldMany)(_events(document))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #90 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def decodeMarked(document: _coconut.typing.Union[bytes, str]) -> ConduitT[T.Any, MarkedEvent, Unit]:  #99 (line in Coconut source)
    """
    decodeMarked :: MonadResource m => ByteString -> ConduitM i MarkedEvent m ()
    -- with where each event is in the document
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(yieldMany)(parse_marked(_text(document)) if document else [])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeMarked)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _events(document: _coconut.typing.Union[bytes, str]) -> _coconut.typing.Iterable[Event]:  #107 (line in Coconut source)
    if document:  #108 (line in Coconut source)
        return _coconut_tail_call_of(parse)(_text(document))  #108 (line in Coconut source)
    return []  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events)  #107 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _text(document: _coconut.typing.Union[bytes, str]) -> str:  #112 (line in Coconut source)
        """The text of a document, which can be in UTF-16 if it starts with a byte order mark."""  #112 (line in Coconut source)

        if _coconut.isinstance(document, str):  #115 (line in Coconut source)
            _coconut_case_document_0 = document  #115 (line in Coconut source)
            return _coconut_case_document_0  #115 (line in Coconut source)
        if document.startswith((b"\xff\xfe", b"\xfe\xff")):  #117 (line in Coconut source)
            return _decoded(document, "utf-16")  #118 (line in Coconut source)
        return _decoded(document, "utf-8")  #119 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('0 document', {"document": '_coconut.typing.Union[bytes, str]', "return": 'str'})  #112 (line in Coconut source)
    def _text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """The text of a document, which can be in UTF-16 if it starts with a byte order mark."""  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #115 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #115 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_0  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                document = _coconut_match_set_name_document  #115 (line in Coconut source)

                return document  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #116 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_1  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                document = _coconut_match_set_name_document  #116 (line in Coconut source)
                if document.startswith((b"\xff\xfe", b"\xfe\xff")):  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_decoded)(document, "utf-16")  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_0 = False  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #119 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_2  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                document = _coconut_match_set_name_document  #119 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(document, "utf-8")  #119 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




def _decoded(document: bytes, encoding: str) -> str:  #122 (line in Coconut source)
    try:  #123 (line in Coconut source)
        return document.decode(encoding)  #124 (line in Coconut source)
    except UnicodeDecodeError as err:  #125 (line in Coconut source)
        # a mark counts characters, and these are the ones before the problem
        before = document[:err.start].decode(encoding, "replace")  #127 (line in Coconut source)
        line_start = before.rfind("\n") + 1  #128 (line in Coconut source)
        raise YamlParseException(  #129 (line in Coconut source)
            f"invalid {encoding.upper()} in the document",  #130 (line in Coconut source)
            "",  #131 (line in Coconut source)
            YamlMark(len(before), before.count("\n"), len(before) - line_start)  #132 (line in Coconut source)
            ) from None  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #122 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def decodeFile(path: str) -> ConduitT[T.Any, Event, Unit]:  #136 (line in Coconut source)
    """
    decodeFile :: MonadResource m => FilePath -> ConduitM i Event m ()
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_read(path)), decode)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def decodeFileMarked(path: str) -> ConduitT[T.Any, MarkedEvent, Unit]:  #143 (line in Coconut source)
    """
    decodeFileMarked :: MonadResource m => FilePath -> ConduitM i MarkedEvent m ()
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_read(path)), decodeMarked)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileMarked)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _read(path: str) -> IO[bytes]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _contents(path))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #150 (line in Coconut source)


def _contents(path: str) -> bytes:  #153 (line in Coconut source)
    try:  #154 (line in Coconut source)
        with open(path, "rb") as handle:  #155 (line in Coconut source)
            return handle.read()  #156 (line in Coconut source)
    except FileNotFoundError:  #157 (line in Coconut source)
        raise YamlException("Yaml file not found: " + path) from None  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def encodeWith(options: FormatOptions) -> ConduitT[Event, T.Any, bytes]:  #161 (line in Coconut source)
    """
    encodeWith :: MonadResource m => FormatOptions -> ConduitM Event o m ByteString
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda events: emit(options, events).encode()), sinkList)  #165 (line in Coconut source)


#: encode :: MonadResource m => ConduitM Event o m ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #161 (line in Coconut source)


encode: ConduitT[Event, T.Any, bytes] = encodeWith(defaultFormatOptions)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def encodeFileWith(options: FormatOptions, path: str) -> ConduitT[Event, T.Any, Unit]:  #172 (line in Coconut source)
    """
    encodeFileWith :: MonadResource m => FormatOptions -> FilePath -> ConduitM Event o m ()
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of((bind))(encodeWith(options), (lambda document: liftIO(_write_file(path, document))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFileWith)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def encodeFile(path: str) -> ConduitT[Event, T.Any, Unit]:  #179 (line in Coconut source)
    """
    encodeFile :: MonadResource m => FilePath -> ConduitM Event o m ()
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(encodeFileWith)(defaultFormatOptions, path)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _write_file(path: str, document: bytes) -> IO[Unit]:  #186 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #186 (line in Coconut source)
        lambda: _write_bytes(path, document))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #186 (line in Coconut source)


def _write_bytes(path: str, document: bytes) -> Unit:  #191 (line in Coconut source)
    with open(path, "wb") as handle:  #192 (line in Coconut source)
        handle.write(document)  #193 (line in Coconut source)
    return ()  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #191 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "decode",  #198 (line in Coconut source)
    "decodeMarked",  #199 (line in Coconut source)
    "decodeFile",  #200 (line in Coconut source)
    "decodeFileMarked",  #201 (line in Coconut source)
    "encode",  #202 (line in Coconut source)
    "encodeWith",  #203 (line in Coconut source)
    "encodeFile",  #204 (line in Coconut source)
    "encodeFileWith",  #205 (line in Coconut source)
    "FormatOptions",  #206 (line in Coconut source)
    "defaultFormatOptions",  #207 (line in Coconut source)
    "setWidth",  #208 (line in Coconut source)
    "setTagRendering",  #209 (line in Coconut source)
    "renderScalarTags",  #210 (line in Coconut source)
    "renderAllTags",  #211 (line in Coconut source)
    "renderNoTags",  #212 (line in Coconut source)
    "renderUriTags",  #213 (line in Coconut source)
    "MarkedEvent",  #214 (line in Coconut source)
    "YamlMark",  #215 (line in Coconut source)
    "YamlException",  #216 (line in Coconut source)
    "YamlParseException",  #217 (line in Coconut source)
    "AnchorName",  #218 (line in Coconut source)
    "Anchor",  #219 (line in Coconut source)
    "Event",  #220 (line in Coconut source)
    "EventStreamStart",  #221 (line in Coconut source)
    "EventStreamEnd",  #222 (line in Coconut source)
    "EventDocumentStart",  #223 (line in Coconut source)
    "EventDocumentEnd",  #224 (line in Coconut source)
    "EventAlias",  #225 (line in Coconut source)
    "EventScalar",  #226 (line in Coconut source)
    "EventSequenceStart",  #227 (line in Coconut source)
    "EventSequenceEnd",  #228 (line in Coconut source)
    "EventMappingStart",  #229 (line in Coconut source)
    "EventMappingEnd",  #230 (line in Coconut source)
    "Style",  #231 (line in Coconut source)
    "Any",  #232 (line in Coconut source)
    "Plain",  #233 (line in Coconut source)
    "SingleQuoted",  #234 (line in Coconut source)
    "DoubleQuoted",  #235 (line in Coconut source)
    "Literal",  #236 (line in Coconut source)
    "Folded",  #237 (line in Coconut source)
    "PlainNoTag",  #238 (line in Coconut source)
    "SequenceStyle",  #239 (line in Coconut source)
    "AnySequence",  #240 (line in Coconut source)
    "BlockSequence",  #241 (line in Coconut source)
    "FlowSequence",  #242 (line in Coconut source)
    "MappingStyle",  #243 (line in Coconut source)
    "AnyMapping",  #244 (line in Coconut source)
    "BlockMapping",  #245 (line in Coconut source)
    "FlowMapping",  #246 (line in Coconut source)
    "Tag",  #247 (line in Coconut source)
    "StrTag",  #248 (line in Coconut source)
    "FloatTag",  #249 (line in Coconut source)
    "NullTag",  #250 (line in Coconut source)
    "BoolTag",  #251 (line in Coconut source)
    "SetTag",  #252 (line in Coconut source)
    "IntTag",  #253 (line in Coconut source)
    "SeqTag",  #254 (line in Coconut source)
    "MapTag",  #255 (line in Coconut source)
    "UriTag",  #256 (line in Coconut source)
    "NoTag"]  #257 (line in Coconut source)
