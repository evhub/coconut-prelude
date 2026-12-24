#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae1db6b1

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Text/XML/Stream/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Stream.Parse (from the xml-conduit package): reading XML as a stream of events,
without having to keep the whole document. For small documents, Text.XML is easier.

A parser is a conduit that awaits events, and gives a Maybe, which is Nothing (without
having used any input) if the next element isn't what it's for:

    data Person(age: int, name: str)

    parsePerson = tag_("person", requireAttr("age"), age => (
        content |> fmap$(name => Person(int(age), name))
    ))
    parsePeople = tagNoAttr("people", many(parsePerson))

    runConduit(
        parseLBS(ParseSettings(), b'<people><person age="25">Michael</person></people>')
        .| force("people required", parsePeople)
    )
    # [Person(25, "Michael")]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import codecs as _codecs  #22 (line in Coconut source)
import html.entities as _entities  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)
from functools import partial as _partial  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import Monadic  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.do_notation import do  #28 (line in Coconut source)
from prelude.base.types import Either  #29 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Nothing  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.base.types import maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #30 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  #31 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #32 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #32 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #32 (line in Coconut source)
from prelude.Data.Conduit import await_  #32 (line in Coconut source)
from prelude.Data.Conduit import fuse  #32 (line in Coconut source)
from prelude.Data.Conduit import fuseUpstream  #32 (line in Coconut source)
from prelude.Data.Conduit import leftover  #32 (line in Coconut source)
from prelude.Data.Conduit import mapOutput  #32 (line in Coconut source)
from prelude.Data.Conduit import yield_  #32 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import PositionRange  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #44 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #45 (line in Coconut source)
from prelude.Data.XML.Types import Content  #45 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  #45 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #45 (line in Coconut source)
from prelude.Data.XML.Types import Event  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDocument  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventCDATA  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDocument  #45 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #45 (line in Coconut source)
from prelude.Data.XML.Types import Name  #45 (line in Coconut source)
from prelude.Data.XML.Types import _flat  #45 (line in Coconut source)
from prelude.Data.XML.Types import toName  #45 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import DecodeEntities  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import DecodeIllegalCharacters  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _encoding_of  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _no_text  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _parse_step  # NOQA (re-exported)  #61 (line in Coconut source)


#: type EventPos = (Maybe PositionRange, Event)
if TYPE_CHECKING:  #72 (line in Coconut source)
    EventPos = _coconut.TypeAliasType("EventPos", '(_coconut.typing.Tuple[Maybe[PositionRange], Event])')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    EventPos = _coconut_type_alias('EventPos', '(_coconut.typing.Tuple[Maybe[PositionRange], Event])', _coconut.globals())  #72 (line in Coconut source)



@_coconut_tco  #75 (line in Coconut source)
def decodeXmlEntities(name: str) -> Content:  #75 (line in Coconut source)
    """
    decodeXmlEntities :: DecodeEntities
    -- leaves an entity that isn't one of XML's five as it is
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(ContentEntity)(name)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeXmlEntities)  #75 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def decodeHtmlEntities(name: str) -> Content:  #83 (line in Coconut source)
    """
    decodeHtmlEntities :: DecodeEntities
    -- knows the entities of HTML too
    """  #87 (line in Coconut source)
    if name in _entities.name2codepoint:  #88 (line in Coconut source)
        return _coconut_tail_call_of(ContentText)(chr(_entities.name2codepoint[name]))  #88 (line in Coconut source)
    return _coconut_tail_call_of(ContentEntity)(name)  #88 (line in Coconut source)


# Events from documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHtmlEntities)  #83 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _stepping(step: T.Any, state: T.Any) -> Conduit[T.Any, T.Any]:  #94 (line in Coconut source)
    """A conduit from one of Internal's step functions."""  #95 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        def _coconut_where_on_input_0(x: Maybe[T.Any]) -> Conduit[T.Any, T.Any]:  #97 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #97 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #97 (line in Coconut source)
                    pass  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #97 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #99 (line in Coconut source)
                _coconut_case_x_0 = _coconut.fields_of(Just)(x)[0]  #99 (line in Coconut source)
                new_state, _coconut_case_outputs_0 = step(state, _coconut_case_x_0)  #100 (line in Coconut source)
                return _then(_C.yieldMany(_coconut_case_outputs_0), lambda: _stepping(step, new_state))  #101 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #102 (line in Coconut source)
                ended, _coconut_case_outputs_1 = step(state, None)  #103 (line in Coconut source)
                return _then(_C.yieldMany(_coconut_case_outputs_1), lambda: _C.yieldMany(step(ended, None)[1]))  #104 (line in Coconut source)


            raise _coconut.NotImplementedError  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'Conduit[T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "Conduit": lambda: Conduit})  #98 (line in Coconut source)
        def _coconut_where_on_input_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not _coconut_match_check_0:  #99 (line in Coconut source)
                if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just):  #99 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)

                    new_state, outputs = step(state, x)  #100 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_C.yieldMany(outputs), lambda: _stepping(step, new_state))  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #102 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)

                    ended, outputs = step(state, None)  #103 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_C.yieldMany(outputs), lambda: _C.yieldMany(step(ended, None)[1]))  #104 (line in Coconut source)



            if _coconut_match_check_0 is False:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def on_input:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_on_input_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stepping)  #94 (line in Coconut source)


class _Undecoded(_coconut.typing.NamedTuple("_Undecoded", [("start", 'bytes')])):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('start',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        start: bytes  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #107 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    def _decode_step(state: T.Any, chunk: _coconut.typing.Optional[bytes]) -> (_coconut.typing.Tuple[T.Any, T.List[str]]):  #110 (line in Coconut source)
        """Decodes bytes, once there are enough of them to know how."""  #110 (line in Coconut source)

        if _coconut.isinstance(state, _Undecoded):  #113 (line in Coconut source)
            start = state.start  #113 (line in Coconut source)
            found = start + (chunk or b"")  #114 (line in Coconut source)
# (it might be the beginning of a declaration, or already is one)
            declared = b"<?xml".startswith(found[:5]) and b"?>" not in found  #116 (line in Coconut source)
            if chunk is not None and (len(found) < 4 or declared):  #117 (line in Coconut source)
                return (_Undecoded(found), [])  #118 (line in Coconut source)
            name, skipped = _encoding_of(found)  #119 (line in Coconut source)
            _coconut_case_decoder_0 = _codecs.getincrementaldecoder(name)()  #120 (line in Coconut source)
            return (_coconut_case_decoder_0, [_coconut_case_decoder_0.decode(found[skipped:], chunk is None),])  #121 (line in Coconut source)
        _coconut_case_decoder_1 = state  #122 (line in Coconut source)
        _coconut_where_text_0 = _coconut_case_decoder_1.decode(chunk or b"", chunk is None)  #123 (line in Coconut source)


        return (_coconut_case_decoder_1, [_coconut_where_text_0,] if _coconut_where_text_0 else [])  #122 (line in Coconut source)

else:  #110 (line in Coconut source)
    @_coconut_match_params('1 state, chunk', {"state": 'T.Any', "chunk": '_coconut.typing.Optional[bytes]', "return": '(_coconut.typing.Tuple[T.Any, T.List[str]])'})  #110 (line in Coconut source)
    def _decode_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """Decodes bytes, once there are enough of them to know how."""  #110 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Undecoded):  #113 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Undecoded and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Undecoded, '_Undecoded', 1)  #113 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_5  #113 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_6[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                start = _coconut_match_set_name_start  #113 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #113 (line in Coconut source)

                found = start + (chunk or b"")  #114 (line in Coconut source)

                declared = b"<?xml".startswith(found[:5]) and b"?>" not in found  #116 (line in Coconut source)
                if chunk is not None and (len(found) < 4 or declared):  #117 (line in Coconut source)
                    return (_Undecoded(found), [])  #118 (line in Coconut source)
                name, skipped = _encoding_of(found)  #119 (line in Coconut source)
                decoder = _codecs.getincrementaldecoder(name)()  #120 (line in Coconut source)
                return (decoder, [decoder.decode(found[skipped:], chunk is None),])  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("decoder" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("decoder")  #122 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #122 (line in Coconut source)
                _coconut_match_set_name_decoder = _coconut_match_temp_7  #122 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_match_temp_8  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #122 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #122 (line in Coconut source)

                _coconut_where_text_0 = decoder.decode(chunk or b"", chunk is None)  #123 (line in Coconut source)


                return (decoder, [_coconut_where_text_0,] if _coconut_where_text_0 else [])  #122 (line in Coconut source)


        if _coconut_match_check_1 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decode_step:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




@_coconut_tco  #123 (line in Coconut source)
def detectUtf() -> Conduit[bytes, str]:  #126 (line in Coconut source)
    """
    detectUtf :: MonadThrow m => ConduitT ByteString Text m ()
    -- decodes a document, whose encoding is known from its byte order mark,
    --  or its first characters, or the encoding that it says it has
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_stepping)(_decode_step, _Undecoded(b""))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(detectUtf)  #126 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def parseBytes(settings: ParseSettings) -> Conduit[bytes, Event]:  #135 (line in Coconut source)
    """
    parseBytes :: MonadThrow m => ParseSettings -> ConduitT ByteString Event m ()
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(mapOutput)(_coconut.operator.itemgetter((1)), parseBytesPos(settings))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBytes)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def parseBytesPos(settings: ParseSettings) -> Conduit[bytes, EventPos]:  #142 (line in Coconut source)
    """
    parseBytesPos :: MonadThrow m => ParseSettings -> ConduitT ByteString EventPos m ()
    -- with where each event is in the document
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(detectUtf(), parseTextPos(settings))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBytesPos)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def parseText(settings: ParseSettings) -> Conduit[str, Event]:  #150 (line in Coconut source)
    """
    parseText :: MonadThrow m => ParseSettings -> ConduitT Text Event m ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(mapOutput)(_coconut.operator.itemgetter((1)), parseTextPos(settings))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def parseTextPos(settings: ParseSettings) -> Conduit[str, EventPos]:  #157 (line in Coconut source)
    """
    parseTextPos :: MonadThrow m => ParseSettings -> ConduitT Text EventPos m ()
    -- throws a ParseError (from Data.Conduit.Attoparsec) at the first thing
    --  that isn't XML, after the events before it. That every element ends
    --  is for whatever reads the events to check.
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #164 (line in Coconut source)
        (seqM)(  #166 (line in Coconut source)
        yield_((nothing, EventBeginDocument())),  #165 (line in Coconut source)
        _stepping(_partial(_parse_step, settings), _no_text)),  #166 (line in Coconut source)
        yield_((nothing, EventEndDocument())))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTextPos)  #157 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def parseFile(settings: ParseSettings, path: str) -> ConduitT[T.Any, Event, Unit]:  #171 (line in Coconut source)
    """
    parseFile :: MonadResource m => ParseSettings -> FilePath -> ConduitT i Event m ()
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_C.sourceFile(path), parseBytes(settings))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFile)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> ConduitT[T.Any, Event, Unit]:  #178 (line in Coconut source)
    """
    parseLBS :: MonadThrow m => ParseSettings -> ByteString -> ConduitT i Event m ()
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yield_(document), parseBytes(settings))  #182 (line in Coconut source)


# What can go wrong:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #178 (line in Coconut source)


class XmlException(Exception):  #188 (line in Coconut source)
    """
    data XmlException
        = XmlException {xmlErrorMessage :: String, xmlBadInput :: Maybe Event}
        | InvalidEndElement Name (Maybe Event)
        | InvalidEntity String (Maybe Event)
        | MissingAttribute String
        | UnparsedAttributes [(Name, [Content])]
    -- catch this for any of them
    """  #197 (line in Coconut source)

    def __init__(self, xmlErrorMessage: str, xmlBadInput: Maybe[Event]=nothing) -> None:  #199 (line in Coconut source)
        super().__init__(xmlErrorMessage, xmlBadInput)  #200 (line in Coconut source)
        self.xmlErrorMessage = xmlErrorMessage  # NOQA (an exception's fields)  #201 (line in Coconut source)
        self.xmlBadInput = xmlBadInput  # NOQA (an exception's fields)  #202 (line in Coconut source)


    @_coconut_tco  #204 (line in Coconut source)
    def __str__(self) -> str:  #204 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #204 (line in Coconut source)
            f"Error while parsing XML: {self.xmlErrorMessage}",  #205 (line in Coconut source)
            lambda event: f"Error while parsing XML event {event!r}: {self.xmlErrorMessage}",  #206 (line in Coconut source)
            self.xmlBadInput)  #207 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #204 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #204 (line in Coconut source)

class InvalidEndElement(XmlException):  #211 (line in Coconut source)
    """
    InvalidEndElement :: Name -> Maybe Event -> XmlException
    -- what there was where the element with this name should have ended
    """  #215 (line in Coconut source)

    def __init__(self, name: Name, event: Maybe[Event]) -> None:  #217 (line in Coconut source)
        super().__init__(  #218 (line in Coconut source)
            f"expected </{name.nameLocalName}>, got {maybe('nothing', repr, event)}", event)  #219 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #221 (line in Coconut source)


    def __str__(self) -> str:  #223 (line in Coconut source)
        return f"Error while parsing XML event: {self.xmlErrorMessage}"  #223 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #223 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

class InvalidEntity(XmlException):  #226 (line in Coconut source)
    """
    InvalidEntity :: String -> Maybe Event -> XmlException
    """  #229 (line in Coconut source)


class MissingAttribute(XmlException):  #232 (line in Coconut source)
    """
    MissingAttribute :: String -> XmlException
    """  #235 (line in Coconut source)

    def __str__(self) -> str:  #237 (line in Coconut source)
        return f"Missing required attribute: {self.xmlErrorMessage}"  #237 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #237 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #237 (line in Coconut source)

class UnparsedAttributes(XmlException):  #240 (line in Coconut source)
    """
    UnparsedAttributes :: [(Name, [Content])] -> XmlException
    """  #243 (line in Coconut source)

    def __init__(self, attributes: Attributes) -> None:  #245 (line in Coconut source)
        super().__init__(f"{len(attributes)} remaining unparsed attributes")  #246 (line in Coconut source)
        self.attributes = attributes  # NOQA (an exception's fields)  #247 (line in Coconut source)


# Matching names:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #247 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #247 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #259 (line in Coconut source)
if TYPE_CHECKING:  #253 (line in Coconut source)
    class _coconut_data_fields_NameMatcher(_coconut.typing.Tuple['_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #253 (line in Coconut source)
        __match_args__ = ('runNameMatcher',)  #253 (line in Coconut source)
        def __new__(cls, runNameMatcher: '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]'):  #253 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #253 (line in Coconut source)
        @_coconut.property  #253 (line in Coconut source)
        def runNameMatcher(self) -> '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]':  #253 (line in Coconut source)
            raise _coconut.NotImplementedError()  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    class _coconut_data_fields_NameMatcher(_coconut.typing.NamedTuple("NameMatcher", [("runNameMatcher", '_coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #253 (line in Coconut source)
        __slots__ = ()  #253 (line in Coconut source)
class NameMatcher(_coconut_data_fields_NameMatcher[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #253 (line in Coconut source)
    """
    newtype NameMatcher a = NameMatcher {runNameMatcher :: Name -> Maybe a}
    -- an Alternative. Wherever a function takes one, a Name or a str is one
    --  for just that name.
    """  #258 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('runNameMatcher',)  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        runNameMatcher: _coconut.typing.Callable[[Name], Maybe[_coconut_typevar_A_0]]  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runNameMatcher,) = _coconut.data_field_getters(1)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NameMatcher[_coconut_typevar_B_0]:  #259 (line in Coconut source)
        return NameMatcher(lambda name: fmap(func, self.runNameMatcher(name)))  #259 (line in Coconut source)


    @staticmethod  #261 (line in Coconut source)
    def __pure__(x: T.Any) -> NameMatcher[T.Any]:  #262 (line in Coconut source)
        return NameMatcher(const(Just(x)))  #262 (line in Coconut source)


    def __ap__(self, other: T.Any) -> NameMatcher[T.Any]:  #264 (line in Coconut source)
        return NameMatcher(lambda name: (bind)(self.runNameMatcher(name), (lambda func: fmap(func, other.runNameMatcher(name)))))  #265 (line in Coconut source)


    @staticmethod  #267 (line in Coconut source)
    def __empty__() -> NameMatcher[T.Any]:  #268 (line in Coconut source)
        return NameMatcher(const(nothing))  #268 (line in Coconut source)


    def __alt__(self, other: T.Any) -> NameMatcher[T.Any]:  #270 (line in Coconut source)
        return NameMatcher(lambda name: maybe(_matcher(other).runNameMatcher(name), Just, self.runNameMatcher(name)))  #271 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runNameMatcher',))  #271 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #274 (line in Coconut source)
if TYPE_CHECKING:  #274 (line in Coconut source)
    _Matcher = _coconut.TypeAliasType("_Matcher", '_coconut.typing.Union[NameMatcher[_coconut_typevar_A_1], Name, str]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    _Matcher = _coconut_type_alias('_Matcher', '_coconut.typing.Union[NameMatcher[_coconut_typevar_A_1], Name, str]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #274 (line in Coconut source)



def matching(pred: _coconut.typing.Callable[[Name], bool]) -> NameMatcher[Name]:  #277 (line in Coconut source)
    """
    matching :: (Name -> Bool) -> NameMatcher Name
    """  #280 (line in Coconut source)
    return NameMatcher(lambda name: Just(name) if pred(name) else nothing)  #281 (line in Coconut source)


#: anyName :: NameMatcher Name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #277 (line in Coconut source)


anyName: NameMatcher[Name] = matching(const(True))  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def anyOf(names: _coconut.typing.Iterable[(_coconut.typing.Union[Name, str])]) -> NameMatcher[Name]:  #288 (line in Coconut source)
    """
    anyOf :: [Name] -> NameMatcher Name
    """  #291 (line in Coconut source)
    _coconut_where_wanted_0 = {*map(toName, names)}  #293 (line in Coconut source)


    return _coconut_tail_call_of(matching)(_coconut_complex_partial(_coconut_in, {1: (_coconut_where_wanted_0)}, 2, ()))  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyOf)  #288 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _matcher(x: T.Any) -> NameMatcher[T.Any]:  #296 (line in Coconut source)

        if _coconut.isinstance(x, NameMatcher):  #298 (line in Coconut source)
            _coconut_case_x_1 = x  #298 (line in Coconut source)
            return _coconut_case_x_1  #298 (line in Coconut source)
        return matching(_coconut_complex_partial(_coconut.operator.eq, {1: toName(x)}, 2, ()))  #299 (line in Coconut source)


# Reading attributes:


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'NameMatcher[T.Any]'})  #297 (line in Coconut source)
    def _matcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #298 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, NameMatcher):  #298 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                x = _coconut_match_set_name_x  #298 (line in Coconut source)

                return x  #298 (line in Coconut source)

        if not _coconut_match_check_2:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_2 = True  #299 (line in Coconut source)
            if _coconut_match_check_2:  #299 (line in Coconut source)
                x = _coconut_match_set_name_x  #299 (line in Coconut source)

                return _coconut_tail_call_of(matching)(_coconut_complex_partial(_coconut.operator.eq, {1: toName(x)}, 2, ()))  #299 (line in Coconut source)






        if _coconut_match_check_2 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matcher:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #327 (line in Coconut source)
if TYPE_CHECKING:  #305 (line in Coconut source)
    class _coconut_data_fields_AttrParser(_coconut.typing.Tuple['_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #305 (line in Coconut source)
        __match_args__ = ('runAttrParser',)  #305 (line in Coconut source)
        def __new__(cls, runAttrParser: '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]'):  #305 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #305 (line in Coconut source)
        @_coconut.property  #305 (line in Coconut source)
        def runAttrParser(self) -> '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]':  #305 (line in Coconut source)
            raise _coconut.NotImplementedError()  #305 (line in Coconut source)
else:  #305 (line in Coconut source)
    class _coconut_data_fields_AttrParser(_coconut.typing.NamedTuple("AttrParser", [("runAttrParser", '_coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #305 (line in Coconut source)
        __slots__ = ()  #305 (line in Coconut source)
class AttrParser(_coconut_data_fields_AttrParser[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #305 (line in Coconut source)
    """
    newtype AttrParser a
    -- a Monad and an Alternative that uses up attributes, in any order
    """  #309 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ('runAttrParser',)  #305 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #305 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #305 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        runAttrParser: _coconut.typing.Callable[[Attributes], Either[Exception, (_coconut.typing.Tuple[Attributes, _coconut_typevar_A_2])]]  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runAttrParser,) = _coconut.data_field_getters(1)  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)

    @staticmethod  #310 (line in Coconut source)
    def __pure__(x: T.Any) -> AttrParser[T.Any]:  #311 (line in Coconut source)
        return AttrParser(lambda attributes: Right((attributes, x)))  #311 (line in Coconut source)


    @_coconut_tco  #313 (line in Coconut source)
    def __fmap__(self  #313 (line in Coconut source)
        , func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> AttrParser[_coconut_typevar_B_1]:  #314 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #313 (line in Coconut source)
            lambda x: AttrParser(lambda rest: Right((rest, func(x)))))  #314 (line in Coconut source)


    def __bind__(  #317 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_2],  #318 (line in Coconut source)
        AttrParser[_coconut_typevar_B_2]]) -> AttrParser[_coconut_typevar_B_2]:  #317 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                attributes = _coconut.typing.cast(_coconut.typing.Any, None)  #317 (line in Coconut source)
            else:  #317 (line in Coconut source)
                try: attributes = _coconut_lambda_locals_0['attributes'] if 'attributes' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #317 (line in Coconut source)
                except _coconut.NameError: pass  #317 (line in Coconut source)
            @_coconut_tco  #317 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #317 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
                _coconut_match_check_3 = False  #317 (line in Coconut source)
                if TYPE_CHECKING:  #317 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #317 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #317 (line in Coconut source)
                    rest = _coconut_sentinel  #317 (line in Coconut source)
                    x = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #317 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #317 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
                if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #317 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #317 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[0]  #317 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_3 = True  #317 (line in Coconut source)
                if _coconut_match_check_3:  #317 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #317 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'self.runAttrParser(attributes) `bind` (def ((rest, x)) => _attr_parser(func(x)).runAttrParser(rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
                if _coconut_match_check_3 is False:  #317 (line in Coconut source)
                    raise _coconut_FunctionMatchError('self.runAttrParser(attributes) `bind` (def ((rest, x)) => _attr_parser(func(x)).runAttrParser(rest))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
                return _coconut_tail_call_of(_attr_parser(func(x)).runAttrParser)(rest)  #318 (line in Coconut source)

            return _coconut_lambda_0  #317 (line in Coconut source)
        return AttrParser(lambda attributes:  #317 (line in Coconut source)
            ((bind)(self.runAttrParser(attributes), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: attributes, )))))))  #318 (line in Coconut source)


    @staticmethod  #321 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def __empty__() -> AttrParser[T.Any]:  #322 (line in Coconut source)
        return _coconut_tail_call_of(_attr_error)(XmlException("AttrParser.empty"))  #322 (line in Coconut source)


    @staticmethod  #324 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def __throwM__(err: Exception) -> AttrParser[T.Any]:  #325 (line in Coconut source)
        return _coconut_tail_call_of(_attr_error)(err)  #325 (line in Coconut source)


    def __alt__(self, other: AttrParser[_coconut_typevar_B_3]) -> AttrParser[_coconut.typing.Union[_coconut_typevar_A_2, _coconut_typevar_B_3]]:  #327 (line in Coconut source)
        @_coconut_tco  #328 (line in Coconut source)
        def first(attributes: Attributes) -> Either[Exception, (_coconut.typing.Tuple[Attributes, T.Any])]:  #328 (line in Coconut source)
            found = self.runAttrParser(attributes)  #329 (line in Coconut source)
            if (isinstance)(found, Right):  #330 (line in Coconut source)
                return found  #330 (line in Coconut source)
            return _coconut_tail_call_of(_attr_parser(other).runAttrParser)(attributes)  #330 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(first, None, lambda: {"Attributes": lambda: Attributes, "Either": lambda: Either, "Exception": lambda: Exception, "_coconut": lambda: _coconut, "T": lambda: T})  #328 (line in Coconut source)


        return AttrParser(first)  #332 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runAttrParser',))  #332 (line in Coconut source)

def _attr_error(err: Exception) -> AttrParser[T.Any]:  #335 (line in Coconut source)
    return AttrParser(lambda _: Left(err))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attr_error)  #335 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    def _attr_parser(p: T.Any) -> AttrParser[T.Any]:  #338 (line in Coconut source)
        """An AttrParser from one, or from a pure."""  #338 (line in Coconut source)

        if _coconut.isinstance(p, AttrParser):  #341 (line in Coconut source)
            _coconut_case_p_0 = p  #341 (line in Coconut source)
            return _coconut_case_p_0  #341 (line in Coconut source)
        return asTypeOf(p, _no_attr)  #342 (line in Coconut source)


else:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'AttrParser[T.Any]'})  #339 (line in Coconut source)
    def _attr_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #338 (line in Coconut source)
        """An AttrParser from one, or from a pure."""  #338 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #338 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #338 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #338 (line in Coconut source)
        if not _coconut_match_check_4:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #341 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, AttrParser):  #341 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_12  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_4 = True  #341 (line in Coconut source)
            if _coconut_match_check_4:  #341 (line in Coconut source)
                p = _coconut_match_set_name_p  #341 (line in Coconut source)

                return p  #341 (line in Coconut source)

        if not _coconut_match_check_4:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #342 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_4 = True  #342 (line in Coconut source)
            if _coconut_match_check_4:  #342 (line in Coconut source)
                p = _coconut_match_set_name_p  #342 (line in Coconut source)

                return _coconut_tail_call_of(asTypeOf)(p, _no_attr)  #342 (line in Coconut source)



        if _coconut_match_check_4 is False:  #338 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _attr_parser:', _coconut_match_args, _coconut_match_kwargs)  #338 (line in Coconut source)




_no_attr: AttrParser[Unit] = AttrParser.__pure__(())  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #348 (line in Coconut source)

def optionalAttrRaw(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[_coconut_typevar_B_4]]) -> AttrParser[Maybe[_coconut_typevar_B_4]]:  #348 (line in Coconut source)
    """
    optionalAttrRaw :: ((Name, [Content]) -> Maybe b) -> AttrParser (Maybe b)
    -- uses up the first attribute that func gives a Just for
    """  #352 (line in Coconut source)
    return AttrParser(lambda attributes: Right(_first_found(func, attributes, 0)))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalAttrRaw)  #348 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def _first_found(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[T.Any]], attributes: Attributes, i: int) -> (_coconut.typing.Tuple[Attributes, Maybe[T.Any]]):  #356 (line in Coconut source)
    while True:  #356 (line in Coconut source)
        if i == len(attributes):  #357 (line in Coconut source)
            return (attributes, nothing)  #358 (line in Coconut source)
        found = func(attributes[i])  #359 (line in Coconut source)
        if (isinstance)(found, Just):  #360 (line in Coconut source)
            return ([*attributes[:i], *attributes[i + 1:]], found)  #361 (line in Coconut source)
        try:  #362 (line in Coconut source)
            _coconut_tre_check_0 = _first_found is _coconut_recursive_func_0  #362 (line in Coconut source)
        except _coconut.NameError:  #362 (line in Coconut source)
            _coconut_tre_check_0 = False  #362 (line in Coconut source)
        if _coconut_tre_check_0:  #362 (line in Coconut source)
            (func, attributes, i,) = (func, attributes, i + 1,)  #362 (line in Coconut source)
            continue  #362 (line in Coconut source)
        else:  #362 (line in Coconut source)
            return _coconut_tail_call_of(_first_found)(func, attributes, i + 1)  #362 (line in Coconut source)
        return None  #356 (line in Coconut source)


_coconut_recursive_func_0 = _first_found  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_found)  #356 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def requireAttrRaw(msg: str, func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])], Maybe[_coconut_typevar_B_5]]) -> AttrParser[_coconut_typevar_B_5]:  #365 (line in Coconut source)
    """
    requireAttrRaw :: String -> ((Name, [Content]) -> Maybe b) -> AttrParser b
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of((bind))(optionalAttrRaw(func), _coconut_partial(maybe, _attr_error(MissingAttribute(msg)), AttrParser.__pure__))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireAttrRaw)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def attr(name: _coconut.typing.Union[Name, str]) -> AttrParser[Maybe[str]]:  #372 (line in Coconut source)
    """
    attr :: Name -> AttrParser (Maybe Text)
    """  #375 (line in Coconut source)
    if TYPE_CHECKING:  #376 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Just(_flat(value)) if key == name else nothing) for [key, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #376 (line in Coconut source)
    else:  #376 (line in Coconut source)
        @_coconut_tco  #376 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #376 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)
            _coconut_match_check_5 = False  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #376 (line in Coconut source)
                key = _coconut_sentinel  #376 (line in Coconut source)
                value = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #376 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #376 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_14[0]  #376 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_14[1]  #376 (line in Coconut source)
                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                        _coconut_match_check_5 = True  #376 (line in Coconut source)
            if _coconut_match_check_5:  #376 (line in Coconut source)
                key = _coconut_match_set_name_key  #376 (line in Coconut source)
                value = _coconut_match_set_name_value  #376 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #376 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'optionalAttrRaw(def ((key, value)) => Just(_flat(value)) if key == name else nothing)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)
            if _coconut_match_check_5 is False:  #376 (line in Coconut source)
                raise _coconut_FunctionMatchError('optionalAttrRaw(def ((key, value)) => Just(_flat(value)) if key == name else nothing)', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)
            if key == name:  #376 (line in Coconut source)
                return _coconut_tail_call_of(Just)(_flat(value))  #376 (line in Coconut source)
            return nothing  #376 (line in Coconut source)

    return _coconut_tail_call_of(optionalAttrRaw)(((lambda _coconut_lambda_arg_0: ([(Just(_flat(value)) if key == name else nothing) for [key, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #372 (line in Coconut source)


optionalAttr = attr  #379 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def requireAttr(name: _coconut.typing.Union[Name, str]) -> AttrParser[str]:  #382 (line in Coconut source)
    """
    requireAttr :: Name -> AttrParser Text
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of((bind))(attr(name), _coconut_partial(maybe,  #386 (line in Coconut source)
        _attr_error(XmlException(f"Missing attribute: {toName(name).clark}")), AttrParser.__pure__))  #387 (line in Coconut source)


#: ignoreAttrs :: AttrParser ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireAttr)  #382 (line in Coconut source)


ignoreAttrs: AttrParser[Unit] = AttrParser(lambda _: Right(([], ())))  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


# Reading elements:


if TYPE_CHECKING:  #398 (line in Coconut source)
    def _is_whitespace(event: Event) -> bool:  #398 (line in Coconut source)
        """Whether an event isn't part of what an element has in it."""  #398 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if (isinstance)(event, (EventBeginElement, EventEndElement)):  #401 (line in Coconut source)
            return False  #401 (line in Coconut source)
        if (_coconut.isinstance(event, EventContent) or _coconut.isinstance(event, EventCDATA)) and _coconut.bool():  #402 (line in Coconut source)
            text = _coconut_sentinel  #402 (line in Coconut source)
            return not text.strip()  #402 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #403 (line in Coconut source)
            return False  #403 (line in Coconut source)
        return True  #404 (line in Coconut source)


else:  #398 (line in Coconut source)
    @_coconut_match_params('0 event', {"event": 'Event', "return": 'bool'})  #398 (line in Coconut source)
    def _is_whitespace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
        """Whether an event isn't part of what an element has in it."""  #398 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #398 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #398 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #398 (line in Coconut source)
        if not _coconut_match_check_6:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #401 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_15  #401 (line in Coconut source)
                if not _coconut_match_kwargs:  #401 (line in Coconut source)
                    _coconut_match_check_6 = True  #401 (line in Coconut source)
            if _coconut_match_check_6:  #401 (line in Coconut source)
                event = _coconut_match_set_name_event  #401 (line in Coconut source)
                if (isinstance)(event, (EventBeginElement, EventEndElement)):  #401 (line in Coconut source)

                    return False  #401 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_6 = False  #401 (line in Coconut source)

        if not _coconut_match_check_6:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 1:  #402 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_6 = True  #402 (line in Coconut source)
            if _coconut_match_check_6:  #402 (line in Coconut source)
                _coconut_match_check_6 = False  #402 (line in Coconut source)
                if not _coconut_match_check_6:  #402 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, EventContent):  #402 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #402 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #402 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, ContentText):  #402 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #402 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_19[0]  #402 (line in Coconut source)
                                    _coconut_match_check_6 = True  #402 (line in Coconut source)
                    if _coconut_match_check_6:  #402 (line in Coconut source)
                        text = _coconut_match_set_name_text  #402 (line in Coconut source)

                if not _coconut_match_check_6:  #402 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_16  #402 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, EventCDATA):  #402 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #402 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_21[0]  #402 (line in Coconut source)
                            _coconut_match_check_6 = True  #402 (line in Coconut source)
                    if _coconut_match_check_6:  #402 (line in Coconut source)
                        text = _coconut_match_set_name_text  #402 (line in Coconut source)


            if _coconut_match_check_6:  #402 (line in Coconut source)

                return not text.strip()  #402 (line in Coconut source)

        if not _coconut_match_check_6:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 1:  #403 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, EventContent):  #403 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_6 = True  #403 (line in Coconut source)
            if _coconut_match_check_6:  #403 (line in Coconut source)

                return False  #403 (line in Coconut source)

        if not _coconut_match_check_6:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_6 = True  #404 (line in Coconut source)
            if _coconut_match_check_6:  #404 (line in Coconut source)

                return True  #404 (line in Coconut source)



        if _coconut_match_check_6 is False:  #398 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_whitespace:', _coconut_match_args, _coconut_match_kwargs)  #398 (line in Coconut source)




@do  #407 (line in Coconut source)
async def _next_event(skipped: T.Any) -> ConduitT[Event, T.Any, (_coconut.typing.Tuple[Maybe[Event], T.Any])]:  #408 (line in Coconut source)
    """The next event that isn't whitespace, and everything that was read for it, last first."""  #409 (line in Coconut source)
    _coconut_case_match_to_0 = await await_  #410 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #411 (line in Coconut source)
        _coconut_match_set_name_event = _coconut_sentinel  #411 (line in Coconut source)
        event = _coconut_sentinel  #411 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #411 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #411 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_24[0]  #411 (line in Coconut source)
            _coconut_case_match_check_0 = True  #411 (line in Coconut source)
    if _coconut_case_match_check_0:  #411 (line in Coconut source)
        event = _coconut_match_set_name_event  #411 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #411 (line in Coconut source)
        return _next_event((event, skipped)) if _is_whitespace(event) else pure((Just(event), (event, skipped)))  #412 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #413 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #413 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #413 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #413 (line in Coconut source)
                _coconut_case_match_check_0 = True  #413 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #413 (line in Coconut source)
            return pure((nothing, skipped))  #414 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #410 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #410 (line in Coconut source)
                _coconut.match_already_handled()  #410 (line in Coconut source)
            else:  #410 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #410 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_event)  #407 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _put_back(events: T.Any) -> ConduitT[Event, T.Any, Unit]:  #417 (line in Coconut source)
    """Puts back what _next_event read."""  #418 (line in Coconut source)
    if events:  #419 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(leftover(events[0]), _put_back(events[1]))  #419 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #417 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _parsed_attributes(parser: AttrParser[T.Any], attributes: Attributes) -> Maybe[T.Any]:  #422 (line in Coconut source)
    _coconut_case_match_to_1 = parser.runAttrParser(attributes)  #423 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #424 (line in Coconut source)
    if TYPE_CHECKING:  #424 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #424 (line in Coconut source)
        x = _coconut_sentinel  #424 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #424 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #424 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #424 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #424 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #424 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27[1]  #424 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #424 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #424 (line in Coconut source)
    if _coconut_case_match_check_1:  #424 (line in Coconut source)
        x = _coconut_match_set_name_x  #424 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #424 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(([], x)) = Just(x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #424 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #424 (line in Coconut source)
    return nothing  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_attributes)  #422 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #428 (line in Coconut source)

@do  #428 (line in Coconut source)
async def tag(  #429 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_3], parser: _coconut.typing.Callable[[_coconut_typevar_A_3], AttrParser[_coconut_typevar_B_6]], func: _coconut.typing.Callable[[_coconut_typevar_B_6], ConduitT[Event, _coconut_typevar_O_0, _coconut_typevar_R_0]]  #430 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_0, Maybe[_coconut_typevar_R_0]]:  #431 (line in Coconut source)
    """
    tag :: MonadThrow m => NameMatcher a -> (a -> AttrParser b) -> (b -> ConduitT Event o m c) -> ConduitT Event o m (Maybe c)
    -- an element with some name, whose attributes are all used up by parser
    --  (which is given what the matcher gave), and whose content is what
    --  func's conduit reads. Whitespace and comments before it and at its
    --  end are skipped.
    """  #438 (line in Coconut source)
    event, read = await _next_event(())  #439 (line in Coconut source)
    _coconut_case_match_to_2 = event  #440 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #441 (line in Coconut source)
    if TYPE_CHECKING:  #441 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #441 (line in Coconut source)
        _coconut_match_set_name_attributes = _coconut_sentinel  #441 (line in Coconut source)
        name = _coconut_sentinel  #441 (line in Coconut source)
        attributes = _coconut_sentinel  #441 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #441 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #441 (line in Coconut source)
        if _coconut_match_temp_29 is not None:  #441 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #441 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_30, EventBeginElement):  #441 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #441 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #441 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_31[0]  #441 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_31[1]  #441 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #441 (line in Coconut source)
    if _coconut_case_match_check_2:  #441 (line in Coconut source)
        name = _coconut_match_set_name_name  #441 (line in Coconut source)
        attributes = _coconut_match_set_name_attributes  #441 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            try: assert _coconut.isinstance(event, Just)  #441 (line in Coconut source)
            finally: pass  #441 (line in Coconut source)
        wanted = (bind)(_matcher(matcher).runNameMatcher(name),  #442 (line in Coconut source)
            (lambda x: _parsed_attributes(_attr_parser(parser(x)), attributes)))  #443 (line in Coconut source)
        _coconut_case_match_to_3 = wanted  #445 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #446 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #446 (line in Coconut source)
            x = _coconut_sentinel  #446 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #446 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #446 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32[0]  #446 (line in Coconut source)
                _coconut_case_match_check_3 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_3:  #446 (line in Coconut source)
            x = _coconut_match_set_name_x  #446 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #446 (line in Coconut source)
            result = await func(x)  #447 (line in Coconut source)
            end, _ = await _next_event(())  #448 (line in Coconut source)
            return (  #449 (line in Coconut source)
                pure(Just(result))  #450 (line in Coconut source)
                if end == Just(EventEndElement(name))  #451 (line in Coconut source)
                else throwM(InvalidEndElement(name, end)))  #452 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #454 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #454 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #454 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #454 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #454 (line in Coconut source)
                return (seqM)(_put_back(read), pure(nothing))  #455 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #445 (line in Coconut source)
                    _coconut.match_already_handled()  #445 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #445 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #445 (line in Coconut source)
                try: assert not _coconut.isinstance(wanted, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #445 (line in Coconut source)
                finally: pass  #445 (line in Coconut source)

    else:  #456 (line in Coconut source)
        return (seqM)(_put_back(read), pure(nothing))  #457 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag)  #428 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def tag_(  #460 (line in Coconut source)
    matcher: _Matcher[_coconut_typevar_A_4], parser: AttrParser[_coconut_typevar_B_7], func: _coconut.typing.Callable[[_coconut_typevar_B_7], ConduitT[Event, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #461 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_1, Maybe[_coconut_typevar_R_1]]:  #462 (line in Coconut source)
    """
    tag' :: MonadThrow m => NameMatcher a -> AttrParser b -> (b -> ConduitT Event o m c) -> ConduitT Event o m (Maybe c)
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(tag)(matcher, const(parser), func)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag_)  #460 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #469 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #469 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def tagNoAttr(matcher: _Matcher[_coconut_typevar_A_5], inside: ConduitT[Event, _coconut_typevar_O_2, _coconut_typevar_R_2]) -> ConduitT[Event, _coconut_typevar_O_2, Maybe[_coconut_typevar_R_2]]:  #469 (line in Coconut source)
    """
    tagNoAttr :: MonadThrow m => NameMatcher a -> ConduitT Event o m b -> ConduitT Event o m (Maybe b)
    -- an element without any attributes
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(tag_)(matcher, _no_attr, const(inside))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagNoAttr)  #469 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #477 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def tagIgnoreAttrs(matcher: _Matcher[_coconut_typevar_A_6], inside: ConduitT[Event, _coconut_typevar_O_3, _coconut_typevar_R_3]) -> ConduitT[Event, _coconut_typevar_O_3, Maybe[_coconut_typevar_R_3]]:  #477 (line in Coconut source)
    """
    tagIgnoreAttrs :: MonadThrow m => NameMatcher a -> ConduitT Event o m b -> ConduitT Event o m (Maybe b)
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(tag_)(matcher, ignoreAttrs, const(inside))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagIgnoreAttrs)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def ignoreEmptyTag(matcher: _Matcher[T.Any]) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #484 (line in Coconut source)
    """
    ignoreEmptyTag :: MonadThrow m => NameMatcher a -> ConduitT Event o m (Maybe ())
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(tagIgnoreAttrs)(matcher, pure(()))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreEmptyTag)  #484 (line in Coconut source)


if TYPE_CHECKING:  #491 (line in Coconut source)
    def _text_of(event: Event) -> _coconut.typing.Optional[str]:  #491 (line in Coconut source)
        """An event's text, or None if there's no more text here. Raises an InvalidEntity."""  #491 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #494 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(EventContent)(event)[0]  #494 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ContentText)  #494 (line in Coconut source)
            _coconut_case_text_0 = _coconut.fields_of(ContentText)(_coconut_case_item_0)[0]  #494 (line in Coconut source)
            return _coconut_case_text_0  #494 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #495 (line in Coconut source)
            _coconut_case_event_0 = _coconut_sentinel  #495 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(EventContent)(event)[0]  #495 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ContentEntity)  #495 (line in Coconut source)
            name = _coconut.fields_of(ContentEntity)(_coconut_case_item_1)[0]  #495 (line in Coconut source)
            raise InvalidEntity(f"Unknown entity: {name!r}", Just(_coconut_case_event_0))  #496 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #497 (line in Coconut source)
            _coconut_case_text_1 = _coconut_sentinel  #497 (line in Coconut source)
            return _coconut_case_text_1  #497 (line in Coconut source)
        _coconut_case_event_1 = _coconut_sentinel  #498 (line in Coconut source)
        if (isinstance)(_coconut_case_event_1, (EventBeginElement, EventEndElement)):  #498 (line in Coconut source)
            return None  #498 (line in Coconut source)
        return ""  #499 (line in Coconut source)


else:  #491 (line in Coconut source)
    @_coconut_match_params('0 event', {"event": 'Event', "return": '_coconut.typing.Optional[str]'})  #491 (line in Coconut source)
    def _text_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """An event's text, or None if there's no more text here. Raises an InvalidEntity."""  #491 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #491 (line in Coconut source)
        if not _coconut_match_check_7:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, EventContent):  #494 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #494 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #494 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, ContentText):  #494 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #494 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_37[0]  #494 (line in Coconut source)
                                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                                    _coconut_match_check_7 = True  #494 (line in Coconut source)
            if _coconut_match_check_7:  #494 (line in Coconut source)
                text = _coconut_match_set_name_text  #494 (line in Coconut source)

                return text  #494 (line in Coconut source)

        if not _coconut_match_check_7:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #495 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #495 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #495 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, EventContent):  #495 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_38  #495 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #495 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #495 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, ContentEntity):  #495 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #495 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #495 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_41[0]  #495 (line in Coconut source)
                                if not _coconut_match_kwargs:  #495 (line in Coconut source)
                                    _coconut_match_check_7 = True  #495 (line in Coconut source)
            if _coconut_match_check_7:  #495 (line in Coconut source)
                event = _coconut_match_set_name_event  #495 (line in Coconut source)
                name = _coconut_match_set_name_name  #495 (line in Coconut source)

                raise InvalidEntity(f"Unknown entity: {name!r}", Just(event))  #496 (line in Coconut source)

        if not _coconut_match_check_7:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 1:  #497 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #497 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, EventCDATA):  #497 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #497 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[0]  #497 (line in Coconut source)
                        if not _coconut_match_kwargs:  #497 (line in Coconut source)
                            _coconut_match_check_7 = True  #497 (line in Coconut source)
            if _coconut_match_check_7:  #497 (line in Coconut source)
                text = _coconut_match_set_name_text  #497 (line in Coconut source)

                return text  #497 (line in Coconut source)

        if not _coconut_match_check_7:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #498 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_44  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_7 = True  #498 (line in Coconut source)
            if _coconut_match_check_7:  #498 (line in Coconut source)
                event = _coconut_match_set_name_event  #498 (line in Coconut source)
                if (isinstance)(event, (EventBeginElement, EventEndElement)):  #498 (line in Coconut source)

                    return None  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_7 = False  #498 (line in Coconut source)

        if not _coconut_match_check_7:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 1:  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_7 = True  #499 (line in Coconut source)
            if _coconut_match_check_7:  #499 (line in Coconut source)

                return ""  #499 (line in Coconut source)



        if _coconut_match_check_7 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_of:', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)




@do  #502 (line in Coconut source)
async def _text_after(before: T.Any) -> ConduitT[Event, T.Any, Maybe[str]]:  #503 (line in Coconut source)
    """All the text here. (Comments in it are skipped, but only text makes it a Just.)"""  #504 (line in Coconut source)
    _coconut_case_match_to_4 = await await_  #505 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #506 (line in Coconut source)
    if TYPE_CHECKING:  #506 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #506 (line in Coconut source)
        _coconut_match_set_name_event = _coconut_sentinel  #506 (line in Coconut source)
        event = _coconut_sentinel  #506 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #506 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #506 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_45[0]  #506 (line in Coconut source)
            _coconut_case_match_check_4 = True  #506 (line in Coconut source)
    if _coconut_case_match_check_4:  #506 (line in Coconut source)
        event = _coconut_match_set_name_event  #506 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #506 (line in Coconut source)
        text = _text_of(event)  #507 (line in Coconut source)
        if text is None:  #508 (line in Coconut source)
            return (seqM)(leftover(event), pure(_joined(before)))  #509 (line in Coconut source)
        return _text_after((text, before) if (isinstance)(event, (EventContent, EventCDATA)) else before)  #510 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #511 (line in Coconut source)
        if TYPE_CHECKING:  #511 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #511 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #511 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #511 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #511 (line in Coconut source)
                _coconut_case_match_check_4 = True  #511 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #511 (line in Coconut source)
            return pure(_joined(before))  #512 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #505 (line in Coconut source)
        if TYPE_CHECKING:  #505 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #505 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #505 (line in Coconut source)
                _coconut.match_already_handled()  #505 (line in Coconut source)
            else:  #505 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #505 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_after)  #502 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def _joined(linked: T.Any) -> Maybe[str]:  #515 (line in Coconut source)
    if linked:  #516 (line in Coconut source)
        return _coconut_tail_call_of(Just)("".join(list(unfold(lambda cell: cell or None, linked))[::-1]))  #516 (line in Coconut source)
    return nothing  #516 (line in Coconut source)


#: contentMaybe :: MonadThrow m => ConduitT Event o m (Maybe Text)
#: -- the text up to the next element or the end of this one, if there's any
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #515 (line in Coconut source)


contentMaybe: ConduitT[Event, T.Any, Maybe[str]] = _text_after(())  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)

#: content :: MonadThrow m => ConduitT Event o m Text
#: -- the same, or "" if there isn't any
content: ConduitT[Event, T.Any, str] = fmap(_coconut_partial(maybe, "", ident), contentMaybe)  #525 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #525 (line in Coconut source)


# Trying things:


_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #531 (line in Coconut source)

@do  #531 (line in Coconut source)
async def orE(  #532 (line in Coconut source)
    first: ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]], second: ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]]  #533 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_4, Maybe[_coconut_typevar_A_7]]:  #534 (line in Coconut source)
    """
    orE :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe a)
    -- the second is only for when the first gives Nothing
    """  #538 (line in Coconut source)
    found = await first  #539 (line in Coconut source)
    return pure(found) if (isinstance)(found, Just) else second  #540 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(orE)  #531 (line in Coconut source)


_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #543 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def choose(parsers: _coconut.typing.Sequence[ConduitT[Event, _coconut_typevar_O_5, Maybe[_coconut_typevar_A_8]]]) -> ConduitT[Event, _coconut_typevar_O_5, Maybe[_coconut_typevar_A_8]]:  #543 (line in Coconut source)
    """
    choose :: Monad m => [ConduitT Event o m (Maybe a)] -> ConduitT Event o m (Maybe a)
    -- the first one that doesn't give Nothing
    """  #547 (line in Coconut source)
    if parsers:  #548 (line in Coconut source)
        return _coconut_tail_call_of(orE)(parsers[0], choose(parsers[1:]))  #548 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #543 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def force(msg: str, m: T.Any) -> T.Any:  #551 (line in Coconut source)
    """
    force :: MonadThrow m => String -> m (Maybe a) -> m a
    -- throws an XmlException with a message instead of giving Nothing
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(maybe, throwM(XmlException(msg)), pure))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #551 (line in Coconut source)


_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #559 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def many(parser: ConduitT[Event, _coconut_typevar_O_6, Maybe[_coconut_typevar_A_9]]) -> ConduitT[Event, _coconut_typevar_O_6, T.List[_coconut_typevar_A_9]]:  #559 (line in Coconut source)
    """
    many :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m [a]
    -- as many as there are
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnore)(parser, pure(nothing))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #559 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def many_(parser: ConduitT[Event, T.Any, Maybe[T.Any]]) -> ConduitT[Event, T.Any, Unit]:  #567 (line in Coconut source)
    """
    many_ :: MonadThrow m => ConduitT Event o m (Maybe a) -> ConduitT Event o m ()
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe, pure(()), lambda _: many_(parser)))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many_)  #567 (line in Coconut source)


_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #574 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #574 (line in Coconut source)

@_coconut_tco  #574 (line in Coconut source)
def manyIgnore(  #574 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_O_7, Maybe[_coconut_typevar_A_10]], ignored: ConduitT[Event, _coconut_typevar_O_7, Maybe[T.Any]]  #575 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_O_7, T.List[_coconut_typevar_A_10]]:  #576 (line in Coconut source)
    """
    manyIgnore :: Monad m => ConduitT Event o m (Maybe a) -> ConduitT Event o m (Maybe b) -> ConduitT Event o m [a]
    -- as many as there are, skipping what the second one reads
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(_many_ignoring)(parser, ignored, ())  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyIgnore)  #574 (line in Coconut source)


@do  #584 (line in Coconut source)
async def _many_ignoring(parser: T.Any, ignored: T.Any, found: T.Any) -> ConduitT[Event, T.Any, T.List[T.Any]]:  #585 (line in Coconut source)
    next_found = await parser  #586 (line in Coconut source)
    if (isinstance)(next_found, Just):  #587 (line in Coconut source)
        return _many_ignoring(parser, ignored, (next_found.x, found))  #588 (line in Coconut source)
    skipped = await ignored  #589 (line in Coconut source)
    if (isinstance)(skipped, Just):  #590 (line in Coconut source)
        return _many_ignoring(parser, ignored, found)  #591 (line in Coconut source)
    return pure(list(unfold(lambda cell: cell or None, found))[::-1])  #592 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many_ignoring)  #584 (line in Coconut source)


_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #595 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #595 (line in Coconut source)
def manySkipping(parser: ConduitT[Event, _coconut_typevar_O_8, Maybe[_coconut_typevar_A_11]]) -> ConduitT[Event, _coconut_typevar_O_8, T.List[_coconut_typevar_A_11]]:  #595 (line in Coconut source)
    """
    many' :: MonadThrow m => ConduitT Event o m (Maybe a) -> ConduitT Event o m [a]
    -- as many as there are, skipping everything else
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnore)(parser, ignoreAnyTreeContent)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manySkipping)  #595 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #603 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #603 (line in Coconut source)

@_coconut_tco  #603 (line in Coconut source)
def manyYield(parser: ConduitT[_coconut_typevar_I_0, _coconut_typevar_B_8, Maybe[_coconut_typevar_B_8]]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_B_8, Unit]:  #603 (line in Coconut source)
    """
    manyYield :: Monad m => ConduitT a b m (Maybe b) -> ConduitT a b m ()
    -- like many, but yields each as soon as it's there
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe, pure(()), lambda x: (seqM)(yield_(x), manyYield(parser))))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyYield)  #603 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def manyIgnoreYield(  #611 (line in Coconut source)
    parser: ConduitT[Event, _coconut_typevar_B_9, Maybe[_coconut_typevar_B_9]], ignored: ConduitT[Event, _coconut_typevar_B_9, Maybe[T.Any]]  #612 (line in Coconut source)
    ) -> ConduitT[Event, _coconut_typevar_B_9, Unit]:  #613 (line in Coconut source)
    """
    manyIgnoreYield :: MonadThrow m => ConduitT Event b m (Maybe b) -> ConduitT Event b m (Maybe ()) -> ConduitT Event b m ()
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of((bind))(parser, _coconut_lambda_partial(maybe,  #617 (line in Coconut source)
        (bind)(ignored, _coconut_lambda_partial(maybe, pure(()), lambda _: manyIgnoreYield(parser, ignored))),  #618 (line in Coconut source)
        lambda x: (seqM)(yield_(x), manyIgnoreYield(parser, ignored))))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyIgnoreYield)  #611 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #623 (line in Coconut source)
def manyYieldSkipping(parser: ConduitT[Event, _coconut_typevar_B_10, Maybe[_coconut_typevar_B_10]]) -> ConduitT[Event, _coconut_typevar_B_10, Unit]:  #623 (line in Coconut source)
    """
    manyYield' :: MonadThrow m => ConduitT Event b m (Maybe b) -> ConduitT Event b m ()
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(manyIgnoreYield)(parser, ignoreAnyTreeContent)  #627 (line in Coconut source)


# Passing elements on, or skipping them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyYieldSkipping)  #623 (line in Coconut source)


@do  #633 (line in Coconut source)
async def _take_content() -> ConduitT[Event, Event, Maybe[Unit]]:  #634 (line in Coconut source)
    _coconut_case_match_to_5 = await await_  #635 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #636 (line in Coconut source)
    if TYPE_CHECKING:  #636 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #636 (line in Coconut source)
        _coconut_match_set_name_event = _coconut_sentinel  #636 (line in Coconut source)
        event = _coconut_sentinel  #636 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #636 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #636 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #636 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_47[0]  #636 (line in Coconut source)
            _coconut_case_match_check_5 = True  #636 (line in Coconut source)
    if _coconut_case_match_check_5:  #636 (line in Coconut source)
        event = _coconut_match_set_name_event  #636 (line in Coconut source)
    if _coconut_case_match_check_5 and not ((isinstance)(event, (EventContent, EventCDATA))):  #636 (line in Coconut source)
        _coconut_case_match_check_5 = False  #636 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #636 (line in Coconut source)
        if TYPE_CHECKING:  #636 (line in Coconut source)
            assert (isinstance)(event, (EventContent, EventCDATA))  #636 (line in Coconut source)
        return (seqM)(yield_(event), pure(Just(())))  #637 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #638 (line in Coconut source)
        if TYPE_CHECKING:  #638 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #638 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #638 (line in Coconut source)
            event = _coconut_sentinel  #638 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just):  #638 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #638 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_48[0]  #638 (line in Coconut source)
                _coconut_case_match_check_5 = True  #638 (line in Coconut source)
        if _coconut_case_match_check_5:  #638 (line in Coconut source)
            event = _coconut_match_set_name_event  #638 (line in Coconut source)
        if _coconut_case_match_check_5 and not (_is_whitespace(event)):  #638 (line in Coconut source)
            _coconut_case_match_check_5 = False  #638 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                assert _is_whitespace(event)  #638 (line in Coconut source)
            return (seqM)(yield_(event), _take_content())  #639 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #640 (line in Coconut source)
        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #640 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #640 (line in Coconut source)
            event = _coconut_sentinel  #640 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just):  #640 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #640 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #640 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_49[0]  #640 (line in Coconut source)
                _coconut_case_match_check_5 = True  #640 (line in Coconut source)
        if _coconut_case_match_check_5:  #640 (line in Coconut source)
            event = _coconut_match_set_name_event  #640 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #640 (line in Coconut source)
            return (seqM)(leftover(event), pure(nothing))  #641 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #642 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #642 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #642 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #642 (line in Coconut source)
                _coconut_case_match_check_5 = True  #642 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #642 (line in Coconut source)
            return pure(nothing)  #643 (line in Coconut source)


#: takeContent :: MonadThrow m => ConduitT Event Event m (Maybe ())
#: -- yields the next event if it's text
    if _coconut_case_match_check_5 is False:  #635 (line in Coconut source)
        if TYPE_CHECKING:  #635 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #635 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #635 (line in Coconut source)
                _coconut.match_already_handled()  #635 (line in Coconut source)
            else:  #635 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #635 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_content)  #633 (line in Coconut source)


takeContent: ConduitT[Event, Event, Maybe[Unit]] = _take_content()  #648 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #648 (line in Coconut source)


@do  #651 (line in Coconut source)
async def takeTree(matcher: _Matcher[T.Any], parser: AttrParser[T.Any]) -> ConduitT[Event, Event, Maybe[Unit]]:  #652 (line in Coconut source)
    """
    takeTree :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event Event m (Maybe ())
    -- yields all the events of an element, if it's one with this name and
    --  attributes that the parser can read (it needn't use all of them)
    """  #657 (line in Coconut source)
    _coconut_case_match_to_6 = await await_  #658 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #659 (line in Coconut source)
    if TYPE_CHECKING:  #659 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #659 (line in Coconut source)
        _coconut_match_set_name_event = _coconut_sentinel  #659 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #659 (line in Coconut source)
        _coconut_match_set_name_attributes = _coconut_sentinel  #659 (line in Coconut source)
        event = _coconut_sentinel  #659 (line in Coconut source)
        name = _coconut_sentinel  #659 (line in Coconut source)
        attributes = _coconut_sentinel  #659 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #659 (line in Coconut source)
        _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #659 (line in Coconut source)
        if _coconut_match_temp_51 is not None:  #659 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_51[0]  #659 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_temp_51[0]  #659 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_52, EventBeginElement):  #659 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #659 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #659 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_53[0]  #659 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_53[1]  #659 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #659 (line in Coconut source)
    if _coconut_case_match_check_6:  #659 (line in Coconut source)
        event = _coconut_match_set_name_event  #659 (line in Coconut source)
        name = _coconut_match_set_name_name  #659 (line in Coconut source)
        attributes = _coconut_match_set_name_attributes  #659 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #659 (line in Coconut source)
        matches = (isinstance)(_matcher(matcher).runNameMatcher(name), Just)  #660 (line in Coconut source)
        if matches and (isinstance)(parser.runAttrParser(attributes), Right):  #661 (line in Coconut source)
            return (seqM)(yield_(event), _take_inside((name, ())))  #662 (line in Coconut source)
        return (seqM)(leftover(event), pure(nothing))  #663 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #664 (line in Coconut source)
        if TYPE_CHECKING:  #664 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #664 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #664 (line in Coconut source)
            event = _coconut_sentinel  #664 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Just):  #664 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #664 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #664 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_54[0]  #664 (line in Coconut source)
                _coconut_case_match_check_6 = True  #664 (line in Coconut source)
        if _coconut_case_match_check_6:  #664 (line in Coconut source)
            event = _coconut_match_set_name_event  #664 (line in Coconut source)
        if _coconut_case_match_check_6 and not (_is_whitespace(event)):  #664 (line in Coconut source)
            _coconut_case_match_check_6 = False  #664 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #664 (line in Coconut source)
            if TYPE_CHECKING:  #664 (line in Coconut source)
                assert _is_whitespace(event)  #664 (line in Coconut source)
            return (seqM)(yield_(event), takeTree(matcher, parser))  #665 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #666 (line in Coconut source)
        if TYPE_CHECKING:  #666 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #666 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #666 (line in Coconut source)
            event = _coconut_sentinel  #666 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Just):  #666 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #666 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #666 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_55[0]  #666 (line in Coconut source)
                _coconut_case_match_check_6 = True  #666 (line in Coconut source)
        if _coconut_case_match_check_6:  #666 (line in Coconut source)
            event = _coconut_match_set_name_event  #666 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #666 (line in Coconut source)
            return (seqM)(leftover(event), pure(nothing))  #667 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #668 (line in Coconut source)
        if TYPE_CHECKING:  #668 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #668 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #668 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #668 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #668 (line in Coconut source)
                _coconut_case_match_check_6 = True  #668 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #668 (line in Coconut source)
            return pure(nothing)  #669 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #658 (line in Coconut source)
        if TYPE_CHECKING:  #658 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #658 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #658 (line in Coconut source)
                _coconut.match_already_handled()  #658 (line in Coconut source)
            else:  #658 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #658 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTree)  #651 (line in Coconut source)


@do  #672 (line in Coconut source)
async def _take_inside(open: T.Any) -> ConduitT[Event, Event, Maybe[Unit]]:  #673 (line in Coconut source)
    """Yields what's left of an element, given the names of it and those inside of it that are open."""  #674 (line in Coconut source)
    if not open:  #675 (line in Coconut source)
        return pure(Just(()))  #676 (line in Coconut source)
    event = await await_  #677 (line in Coconut source)
    name, outer = open  #678 (line in Coconut source)
    _coconut_case_match_to_7 = event  #679 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #680 (line in Coconut source)
    if TYPE_CHECKING:  #680 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #680 (line in Coconut source)
        _coconut_match_set_name_ended = _coconut_sentinel  #680 (line in Coconut source)
        ended = _coconut_sentinel  #680 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Just):  #680 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #680 (line in Coconut source)
        if _coconut_match_temp_57 is not None:  #680 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_match_temp_57[0]  #680 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_58, EventEndElement):  #680 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #680 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #680 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_59[0]  #680 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #680 (line in Coconut source)
    if _coconut_case_match_check_7:  #680 (line in Coconut source)
        ended = _coconut_match_set_name_ended  #680 (line in Coconut source)
    if _coconut_case_match_check_7 and not (ended != name):  #680 (line in Coconut source)
        _coconut_case_match_check_7 = False  #680 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #680 (line in Coconut source)
        if TYPE_CHECKING:  #680 (line in Coconut source)
            try: assert _coconut.isinstance(event, Just)  #680 (line in Coconut source)
            finally: pass  #680 (line in Coconut source)
            assert ended != name  #680 (line in Coconut source)
        return throwM(InvalidEndElement(name, event))  #681 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #682 (line in Coconut source)
        if TYPE_CHECKING:  #682 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #682 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #682 (line in Coconut source)
            found = _coconut_sentinel  #682 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Just):  #682 (line in Coconut source)
            _coconut_match_temp_60 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #682 (line in Coconut source)
            if _coconut_match_temp_60 is not None:  #682 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_60[0]  #682 (line in Coconut source)
                _coconut_case_match_check_7 = True  #682 (line in Coconut source)
        if _coconut_case_match_check_7:  #682 (line in Coconut source)
            found = _coconut_match_set_name_found  #682 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #682 (line in Coconut source)
            await yield_(found)  #683 (line in Coconut source)
            return _take_inside(  #684 (line in Coconut source)
                (found.name, open) if (isinstance)(found, EventBeginElement)  #685 (line in Coconut source)
                else outer if (isinstance)(found, EventEndElement)  #686 (line in Coconut source)
                else open)  #687 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #689 (line in Coconut source)
        if TYPE_CHECKING:  #689 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #689 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #689 (line in Coconut source)
            finally: pass  #689 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Nothing):  #689 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_match_fields(_coconut_case_match_to_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #689 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #689 (line in Coconut source)
                _coconut_case_match_check_7 = True  #689 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #689 (line in Coconut source)
            if TYPE_CHECKING:  #689 (line in Coconut source)
                try: assert _coconut.isinstance(event, Nothing)  #689 (line in Coconut source)
                finally: pass  #689 (line in Coconut source)
            return throwM(InvalidEndElement(name, event))  #690 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #679 (line in Coconut source)
        if TYPE_CHECKING:  #679 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #679 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #679 (line in Coconut source)
                _coconut.match_already_handled()  #679 (line in Coconut source)
            else:  #679 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #679 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #679 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #679 (line in Coconut source)
            finally: pass  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_inside)  #672 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def takeTreeContent(matcher: _Matcher[T.Any], parser: AttrParser[T.Any]) -> ConduitT[Event, Event, Maybe[Unit]]:  #693 (line in Coconut source)
    """
    takeTreeContent :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event Event m (Maybe ())
    -- the same, or text
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(orE)(takeTree(matcher, parser), takeContent)  #698 (line in Coconut source)


#: takeAnyTreeContent :: MonadThrow m => ConduitT Event Event m (Maybe ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTreeContent)  #693 (line in Coconut source)


takeAnyTreeContent: ConduitT[Event, Event, Maybe[Unit]] = takeTreeContent(anyName, ignoreAttrs)  #702 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #702 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def _ignored(  #705 (line in Coconut source)
    p: ConduitT[Event, Event, Maybe[Unit]]  #706 (line in Coconut source)
    ) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #707 (line in Coconut source)
    return _coconut_tail_call_of(fuseUpstream)(p, _C.sinkNull)  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignored)  #705 (line in Coconut source)


@_coconut_tco  #710 (line in Coconut source)
def ignoreTree(matcher: _Matcher[T.Any], parser: AttrParser[T.Any]) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #710 (line in Coconut source)
    """
    ignoreTree :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event o m (Maybe ())
    -- skips an element and everything in it
    """  #714 (line in Coconut source)
    return _coconut_tail_call_of(_ignored)(takeTree(matcher, parser))  #715 (line in Coconut source)


#: ignoreContent :: MonadThrow m => ConduitT Event o m (Maybe ())
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreTree)  #710 (line in Coconut source)


ignoreContent: ConduitT[Event, T.Any, Maybe[Unit]] = _ignored(takeContent)  #719 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #719 (line in Coconut source)


@_coconut_tco  #722 (line in Coconut source)
def ignoreTreeContent(matcher: _Matcher[T.Any], parser: AttrParser[T.Any]) -> ConduitT[Event, T.Any, Maybe[Unit]]:  #722 (line in Coconut source)
    """
    ignoreTreeContent :: MonadThrow m => NameMatcher a -> AttrParser b -> ConduitT Event o m (Maybe ())
    """  #725 (line in Coconut source)
    return _coconut_tail_call_of(_ignored)(takeTreeContent(matcher, parser))  #726 (line in Coconut source)


#: ignoreAnyTreeContent :: MonadThrow m => ConduitT Event o m (Maybe ())
#: -- skips the next element or text, whatever it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreTreeContent)  #722 (line in Coconut source)


ignoreAnyTreeContent: ConduitT[Event, T.Any, Maybe[Unit]] = _ignored(takeAnyTreeContent)  #731 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #731 (line in Coconut source)


__all__ = [  #734 (line in Coconut source)
    "ParseSettings",  #735 (line in Coconut source)
    "DecodeEntities",  #736 (line in Coconut source)
    "DecodeIllegalCharacters",  #737 (line in Coconut source)
    "PositionRange",  #738 (line in Coconut source)
    "decodeXmlEntities",  #739 (line in Coconut source)
    "decodeHtmlEntities",  #740 (line in Coconut source)
    "detectUtf",  #741 (line in Coconut source)
    "parseBytes",  #742 (line in Coconut source)
    "parseBytesPos",  #743 (line in Coconut source)
    "parseText",  #744 (line in Coconut source)
    "parseTextPos",  #745 (line in Coconut source)
    "parseFile",  #746 (line in Coconut source)
    "parseLBS",  #747 (line in Coconut source)
    "XmlException",  #748 (line in Coconut source)
    "InvalidEndElement",  #749 (line in Coconut source)
    "InvalidEntity",  #750 (line in Coconut source)
    "MissingAttribute",  #751 (line in Coconut source)
    "UnparsedAttributes",  #752 (line in Coconut source)
    "NameMatcher",  #753 (line in Coconut source)
    "matching",  #754 (line in Coconut source)
    "anyName",  #755 (line in Coconut source)
    "anyOf",  #756 (line in Coconut source)
    "AttrParser",  #757 (line in Coconut source)
    "optionalAttrRaw",  #758 (line in Coconut source)
    "requireAttrRaw",  #759 (line in Coconut source)
    "attr",  #760 (line in Coconut source)
    "optionalAttr",  #761 (line in Coconut source)
    "requireAttr",  #762 (line in Coconut source)
    "ignoreAttrs",  #763 (line in Coconut source)
    "tag_",  #764 (line in Coconut source)
    "tagNoAttr",  #765 (line in Coconut source)
    "tagIgnoreAttrs",  #766 (line in Coconut source)
    "ignoreEmptyTag",  #767 (line in Coconut source)
    "contentMaybe",  #768 (line in Coconut source)
    "content",  #769 (line in Coconut source)
    "choose",  #770 (line in Coconut source)
    "force",  #771 (line in Coconut source)
    "many",  #772 (line in Coconut source)
    "many_",  #773 (line in Coconut source)
    "manyIgnore",  #774 (line in Coconut source)
    "manySkipping",  #775 (line in Coconut source)
    "manyYield",  #776 (line in Coconut source)
    "manyIgnoreYield",  #777 (line in Coconut source)
    "manyYieldSkipping",  #778 (line in Coconut source)
    "takeContent",  #779 (line in Coconut source)
    "takeTreeContent",  #780 (line in Coconut source)
    "takeAnyTreeContent",  #781 (line in Coconut source)
    "ignoreTree",  #782 (line in Coconut source)
    "ignoreContent",  #783 (line in Coconut source)
    "ignoreTreeContent",  #784 (line in Coconut source)
    "ignoreAnyTreeContent",  #785 (line in Coconut source)
    "EventPos",  #786 (line in Coconut source)
    "tag",  #787 (line in Coconut source)
    "orE",  #788 (line in Coconut source)
    "takeTree"]  #789 (line in Coconut source)
