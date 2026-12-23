#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x586c2477

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)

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
    if document:  #107 (line in Coconut source)
        return _coconut_tail_call_of(parse)(_text(document))  #107 (line in Coconut source)
    return []  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events)  #107 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _text(document: _coconut.typing.Union[bytes, str]) -> str:  #110 (line in Coconut source)
        """The text of a document, which can be in UTF-16 if it starts with a byte order mark."""  #110 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 document', {"document": '_coconut.typing.Union[bytes, str]', "return": 'str'})  #111 (line in Coconut source)
    def _text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """The text of a document, which can be in UTF-16 if it starts with a byte order mark."""  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #110 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_sentinel  #113 (line in Coconut source)
                document = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #113 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #113 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_0  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                document = _coconut_match_set_name_document  #113 (line in Coconut source)

                return document  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_sentinel  #114 (line in Coconut source)
                document = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #114 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_1  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                document = _coconut_match_set_name_document  #114 (line in Coconut source)
                if document.startswith((b"\xff\xfe", b"\xfe\xff")):  #114 (line in Coconut source)

                    return _coconut_tail_call_of(_decoded)(document, "utf-16")  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_sentinel  #115 (line in Coconut source)
                document = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("document" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("document")  #115 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_2  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                document = _coconut_match_set_name_document  #115 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(document, "utf-8")  #115 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




def _decoded(document: bytes, encoding: str) -> str:  #118 (line in Coconut source)
    try:  #119 (line in Coconut source)
        return document.decode(encoding)  #120 (line in Coconut source)
    except UnicodeDecodeError as err:  #121 (line in Coconut source)
# a mark counts characters, and these are the ones before the problem
        before = document[:err.start].decode(encoding, "replace")  #123 (line in Coconut source)
        line_start = before.rfind("\n") + 1  #124 (line in Coconut source)
        raise YamlParseException(  #125 (line in Coconut source)
            f"invalid {encoding.upper()} in the document",  #126 (line in Coconut source)
            "",  #127 (line in Coconut source)
            YamlMark(len(before), before.count("\n"), len(before) - line_start)  #128 (line in Coconut source)
            ) from None  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #118 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def decodeFile(path: str) -> ConduitT[T.Any, Event, Unit]:  #132 (line in Coconut source)
    """
    decodeFile :: MonadResource m => FilePath -> ConduitM i Event m ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_read(path)), decode)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def decodeFileMarked(path: str) -> ConduitT[T.Any, MarkedEvent, Unit]:  #139 (line in Coconut source)
    """
    decodeFileMarked :: MonadResource m => FilePath -> ConduitM i MarkedEvent m ()
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(_read(path)), decodeMarked)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileMarked)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _read(path: str) -> IO[bytes]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _contents(path))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #146 (line in Coconut source)


def _contents(path: str) -> bytes:  #149 (line in Coconut source)
    try:  #150 (line in Coconut source)
        with open(path, "rb") as handle:  #151 (line in Coconut source)
            return handle.read()  #152 (line in Coconut source)
    except FileNotFoundError:  #153 (line in Coconut source)
        raise YamlException("Yaml file not found: " + path) from None  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def encodeWith(options: FormatOptions) -> ConduitT[Event, T.Any, bytes]:  #157 (line in Coconut source)
    """
    encodeWith :: MonadResource m => FormatOptions -> ConduitM Event o m ByteString
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda events: emit(options, events).encode()), sinkList)  #161 (line in Coconut source)


#: encode :: MonadResource m => ConduitM Event o m ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #157 (line in Coconut source)


encode: ConduitT[Event, T.Any, bytes] = encodeWith(defaultFormatOptions)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def encodeFileWith(options: FormatOptions, path: str) -> ConduitT[Event, T.Any, Unit]:  #168 (line in Coconut source)
    """
    encodeFileWith :: MonadResource m => FormatOptions -> FilePath -> ConduitM Event o m ()
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(encodeWith(options), (lambda document: liftIO(_write_file(path, document))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFileWith)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def encodeFile(path: str) -> ConduitT[Event, T.Any, Unit]:  #175 (line in Coconut source)
    """
    encodeFile :: MonadResource m => FilePath -> ConduitM Event o m ()
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(encodeFileWith)(defaultFormatOptions, path)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _write_file(path: str, document: bytes) -> IO[Unit]:  #182 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, document))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #182 (line in Coconut source)


def _write_bytes(path: str, document: bytes) -> Unit:  #185 (line in Coconut source)
    with open(path, "wb") as handle:  #186 (line in Coconut source)
        handle.write(document)  #187 (line in Coconut source)
    return ()  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #185 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "decode",  #192 (line in Coconut source)
    "decodeMarked",  #193 (line in Coconut source)
    "decodeFile",  #194 (line in Coconut source)
    "decodeFileMarked",  #195 (line in Coconut source)
    "encode",  #196 (line in Coconut source)
    "encodeWith",  #197 (line in Coconut source)
    "encodeFile",  #198 (line in Coconut source)
    "encodeFileWith",  #199 (line in Coconut source)
    "FormatOptions",  #200 (line in Coconut source)
    "defaultFormatOptions",  #201 (line in Coconut source)
    "setWidth",  #202 (line in Coconut source)
    "setTagRendering",  #203 (line in Coconut source)
    "renderScalarTags",  #204 (line in Coconut source)
    "renderAllTags",  #205 (line in Coconut source)
    "renderNoTags",  #206 (line in Coconut source)
    "renderUriTags",  #207 (line in Coconut source)
    "MarkedEvent",  #208 (line in Coconut source)
    "YamlMark",  #209 (line in Coconut source)
    "YamlException",  #210 (line in Coconut source)
    "YamlParseException",  #211 (line in Coconut source)
    "AnchorName",  #212 (line in Coconut source)
    "Anchor",  #213 (line in Coconut source)
    "Event",  #214 (line in Coconut source)
    "EventStreamStart",  #215 (line in Coconut source)
    "EventStreamEnd",  #216 (line in Coconut source)
    "EventDocumentStart",  #217 (line in Coconut source)
    "EventDocumentEnd",  #218 (line in Coconut source)
    "EventAlias",  #219 (line in Coconut source)
    "EventScalar",  #220 (line in Coconut source)
    "EventSequenceStart",  #221 (line in Coconut source)
    "EventSequenceEnd",  #222 (line in Coconut source)
    "EventMappingStart",  #223 (line in Coconut source)
    "EventMappingEnd",  #224 (line in Coconut source)
    "Style",  #225 (line in Coconut source)
    "Any",  #226 (line in Coconut source)
    "Plain",  #227 (line in Coconut source)
    "SingleQuoted",  #228 (line in Coconut source)
    "DoubleQuoted",  #229 (line in Coconut source)
    "Literal",  #230 (line in Coconut source)
    "Folded",  #231 (line in Coconut source)
    "PlainNoTag",  #232 (line in Coconut source)
    "SequenceStyle",  #233 (line in Coconut source)
    "AnySequence",  #234 (line in Coconut source)
    "BlockSequence",  #235 (line in Coconut source)
    "FlowSequence",  #236 (line in Coconut source)
    "MappingStyle",  #237 (line in Coconut source)
    "AnyMapping",  #238 (line in Coconut source)
    "BlockMapping",  #239 (line in Coconut source)
    "FlowMapping",  #240 (line in Coconut source)
    "Tag",  #241 (line in Coconut source)
    "StrTag",  #242 (line in Coconut source)
    "FloatTag",  #243 (line in Coconut source)
    "NullTag",  #244 (line in Coconut source)
    "BoolTag",  #245 (line in Coconut source)
    "SetTag",  #246 (line in Coconut source)
    "IntTag",  #247 (line in Coconut source)
    "SeqTag",  #248 (line in Coconut source)
    "MapTag",  #249 (line in Coconut source)
    "UriTag",  #250 (line in Coconut source)
    "NoTag"]  #251 (line in Coconut source)
