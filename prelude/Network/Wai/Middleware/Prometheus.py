#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65a14c75

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Prometheus.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Prometheus (the wai-middleware-prometheus package):
metrics about a web application.

    run(8080, prometheus(def_(PrometheusSettings))(app))

That serves every metric that's registered at /metrics, and counts how long
the application takes to answer, in the histogram
http_request_duration_seconds. For a label that tells its parts apart, turn
that off, and use instrumentHandlerValue:

    settings = PrometheusSettings(prometheusInstrumentApp=False)
    run(8080, prometheus(settings)(
        instrumentHandlerValue(req => "/" + "/".join(req.pathInfo[:1]), app)
    ))

If there are responses made with responseRaw, such as WebSockets, use
instrumentHandlerValueWithFilter(ignoreRawResponses, ...).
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



from prelude.base.classes import asActionOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #26 (line in Coconut source)
from prelude.Network.Wai import Application  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #27 (line in Coconut source)
from prelude.Network.Wai import Middleware  #27 (line in Coconut source)
from prelude.Network.Wai import Request  #27 (line in Coconut source)
from prelude.Network.Wai import Response  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #27 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #27 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #27 (line in Coconut source)
from prelude.Prometheus import Histogram  #37 (line in Coconut source)
from prelude.Prometheus import Info  #37 (line in Coconut source)
from prelude.Prometheus import Label3  #37 (line in Coconut source)
from prelude.Prometheus import Vector  #37 (line in Coconut source)
from prelude.Prometheus import defaultBuckets  #37 (line in Coconut source)
from prelude.Prometheus import exportMetricsAsText  #37 (line in Coconut source)
from prelude.Prometheus import histogram  #37 (line in Coconut source)
from prelude.Prometheus import observe  #37 (line in Coconut source)
from prelude.Prometheus import unsafeRegister  #37 (line in Coconut source)
from prelude.Prometheus import vector  #37 (line in Coconut source)
from prelude.Prometheus import withLabel  #37 (line in Coconut source)
from prelude.System.Clock import Monotonic  #50 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #50 (line in Coconut source)
from prelude.System.Clock import getTime  #50 (line in Coconut source)
from prelude.System.Clock import toNanoSecs  #50 (line in Coconut source)


class PrometheusSettings(_coconut.NamedTuple("PrometheusSettings", [("prometheusEndPoint", '_coconut.typing.Sequence[str]'), ("prometheusInstrumentApp", 'bool'), ("prometheusInstrumentPrometheus", 'bool')])):  #53 (line in Coconut source)
    """
    data PrometheusSettings = PrometheusSettings {
        prometheusEndPoint :: [Text], prometheusInstrumentApp :: Bool, prometheusInstrumentPrometheus :: Bool
    }
    -- the path that the metrics are at, and whether to count how long the
    --  application (as "app") and the metrics (as "prometheus") take
    """  #64 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('prometheusEndPoint', 'prometheusInstrumentApp', 'prometheusInstrumentPrometheus')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        prometheusEndPoint: _coconut.typing.Sequence[str]  #53 (line in Coconut source)
        prometheusInstrumentApp: bool  #53 (line in Coconut source)
        prometheusInstrumentPrometheus: bool  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prometheusEndPoint, prometheusInstrumentApp, prometheusInstrumentPrometheus,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        prometheusEndPoint: _coconut.typing.Sequence[str]=("metrics",),  #54 (line in Coconut source)
        prometheusInstrumentApp: bool=True,  #55 (line in Coconut source)
        prometheusInstrumentPrometheus: bool=True):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prometheusEndPoint, prometheusInstrumentApp, prometheusInstrumentPrometheus))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #53 (line in Coconut source)
        _field_defaults = {"prometheusEndPoint": __new__.__defaults__[0], "prometheusInstrumentApp": __new__.__defaults__[1], "prometheusInstrumentPrometheus": __new__.__defaults__[2]}  #53 (line in Coconut source)
    __record_syntax__ = True  #65 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prometheusEndPoint', 'prometheusInstrumentApp', 'prometheusInstrumentPrometheus'))  #65 (line in Coconut source)

_requestLatency: Vector[Label3, Histogram] = unsafeRegister(  #68 (line in Coconut source)
    vector(("handler", "method", "status_code"), histogram(  #69 (line in Coconut source)
        Info("http_request_duration_seconds", "The HTTP request latencies in seconds."),  #70 (line in Coconut source)
        defaultBuckets)))  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _observed(  #76 (line in Coconut source)
    latencies: Vector[Label3, Histogram],  #77 (line in Coconut source)
    handler: str,  #78 (line in Coconut source)
    method: Maybe[str],  #79 (line in Coconut source)
    status: Maybe[str],  #80 (line in Coconut source)
    start: TimeSpec,  #81 (line in Coconut source)
    end: TimeSpec  #82 (line in Coconut source)
    ) -> IO[Unit]:  #83 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(withLabel(latencies, (handler, maybe("", ident, method), maybe("", ident, status)), (  #84 (line in Coconut source)
        lambda latency: observe(latency, toNanoSecs(end - start) / 1e9))),  #85 (line in Coconut source)
        IO.__pure__(()))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_observed)  #76 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def observeSeconds(  #89 (line in Coconut source)
    handler: str,  #90 (line in Coconut source)
    method: Maybe[str],  #91 (line in Coconut source)
    status: Maybe[str],  #92 (line in Coconut source)
    start: TimeSpec,  #93 (line in Coconut source)
    end: TimeSpec  #94 (line in Coconut source)
    ) -> IO[Unit]:  #95 (line in Coconut source)
    """
    observeSeconds :: Text -> Maybe Text -> Maybe Text -> TimeSpec -> TimeSpec -> IO ()
    -- adds something to the histogram: its label, method, and status, and when
    --  it started and ended
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_observed)(_requestLatency, handler, method, status, start, end)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeSeconds)  #89 (line in Coconut source)


def instrumentHandlerValueWithHistogramAndFilter(  #104 (line in Coconut source)
    latencies: Vector[Label3, Histogram],  #105 (line in Coconut source)
    response_filter: _coconut.typing.Callable[[Response], Maybe[Response]],  #106 (line in Coconut source)
    handler: _coconut.typing.Callable[[Request], str],  #107 (line in Coconut source)
    app: Application  #108 (line in Coconut source)
    ) -> Application:  #109 (line in Coconut source)
    """
    instrumentHandlerValueWithHistogramAndFilter
        :: Vector Label3 Histogram -> (Response -> Maybe Response) -> (Request -> Text) -> Application -> Application
    -- with a histogram of your own, whose labels are for the handler, method,
    --  and status
    """  #115 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def answered(  #117 (line in Coconut source)
        req: Request,  #118 (line in Coconut source)
        respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]],  #119 (line in Coconut source)
        start: TimeSpec,  #120 (line in Coconut source)
        response: Response  #121 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #122 (line in Coconut source)
        _coconut_where_counted_0 = lambda r: (bind)(getTime(Monotonic()), (lambda end: _observed(  #126 (line in Coconut source)
            latencies,  #127 (line in Coconut source)
            handler(req),  #128 (line in Coconut source)
            Just(req.requestMethod.decode(errors="replace")),  #129 (line in Coconut source)
            Just(str(responseStatus(r).statusCode)),  #130 (line in Coconut source)
            start,  #131 (line in Coconut source)
            end)))  #132 (line in Coconut source)

        return _coconut_tail_call_of((bind))(maybe(IO.__pure__(()), _coconut_where_counted_0, response_filter(response)),  #123 (line in Coconut source)
            (lambda _: respond(response)))  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answered, None,  #117 (line in Coconut source)
        lambda: {"Request": lambda: Request,  #118 (line in Coconut source)
        "_coconut": lambda: _coconut, "Response": lambda: Response, "IO": lambda: IO, "ResponseReceived": lambda: ResponseReceived,  #119 (line in Coconut source)
        "TimeSpec": lambda: TimeSpec})  #120 (line in Coconut source)


    return lambda req, respond: (bind)(getTime(Monotonic()),  #135 (line in Coconut source)
        (lambda start: app(req, lambda response: answered(req, respond, start, response))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instrumentHandlerValueWithHistogramAndFilter)  #104 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def instrumentHandlerValueWithFilter(  #140 (line in Coconut source)
    response_filter: _coconut.typing.Callable[[Response], Maybe[Response]],  #141 (line in Coconut source)
    handler: _coconut.typing.Callable[[Request], str],  #142 (line in Coconut source)
    app: Application  #143 (line in Coconut source)
    ) -> Application:  #144 (line in Coconut source)
    """
    instrumentHandlerValueWithFilter
        :: (Response -> Maybe Response) -> (Request -> Text) -> Application -> Application
    -- responses for which the filter gives Nothing aren't counted
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(instrumentHandlerValueWithHistogramAndFilter)(  #150 (line in Coconut source)
        _requestLatency, response_filter, handler, app)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instrumentHandlerValueWithFilter)  #140 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def instrumentHandlerValue(handler: _coconut.typing.Callable[[Request], str], app: Application) -> Application:  #155 (line in Coconut source)
    """
    instrumentHandlerValue :: (Request -> Text) -> Application -> Application
    -- counts how long requests take, with a label made from each one. Keep
    --  the number of different ones small, as each has metrics of its own
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(instrumentHandlerValueWithFilter)(Just, handler, app)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instrumentHandlerValue)  #155 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def ignoreRawResponses(response: Response) -> Maybe[Response]:  #164 (line in Coconut source)
    """
    ignoreRawResponses :: Response -> Maybe Response
    """  #167 (line in Coconut source)
    if (isinstance)(response, ResponseRaw):  #168 (line in Coconut source)
        return nothing  #168 (line in Coconut source)
    return _coconut_tail_call_of(Just)(response)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreRawResponses)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def instrumentApp(handler: str, app: Application) -> Application:  #171 (line in Coconut source)
    """
    instrumentApp :: Text -> Application -> Application
    -- counts how long requests take, with this label
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(instrumentHandlerValue)(const(handler), app)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instrumentApp)  #171 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #180 (line in Coconut source)

@do  #179 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
async def instrumentIO(label: str, io: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #180 (line in Coconut source)
    """
    instrumentIO :: Text -> IO a -> IO a
    -- counts how long an action takes
    """  #184 (line in Coconut source)
    start = await getTime(Monotonic())  #185 (line in Coconut source)
    result = await io  #186 (line in Coconut source)
    end = await getTime(Monotonic())  #187 (line in Coconut source)
    await observeSeconds(label, nothing, nothing, start, end)  #188 (line in Coconut source)
    return pure(result)  #189 (line in Coconut source)


#: metricsApp :: Application
#: -- always answers with the metrics

metricsApp: Application = lambda _req, respond: (bind)(exportMetricsAsText,  #194 (line in Coconut source)
    (lambda metrics: respond(responseLBS(  #195 (line in Coconut source)
        status200, [(hContentType, "text/plain; version=0.0.4"),], metrics))))  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


def prometheus(settings: PrometheusSettings) -> Middleware:  #201 (line in Coconut source)
    """
    prometheus :: PrometheusSettings -> Middleware
    -- serves the metrics, and counts how long requests take
    """  #205 (line in Coconut source)
    _coconut_where_is_metrics_0 = lambda req: req.requestMethod == b"GET" and [*req.pathInfo,] == [  #209 (line in Coconut source)
        *settings.prometheusEndPoint,]  #210 (line in Coconut source)
    _coconut_where_metrics_0 = (  #212 (line in Coconut source)
        instrumentApp("prometheus", metricsApp)  #213 (line in Coconut source)
        if settings.prometheusInstrumentPrometheus  #214 (line in Coconut source)
        else metricsApp)  #215 (line in Coconut source)
    _coconut_where_counted_1 = (  #217 (line in Coconut source)
        _coconut_partial(instrumentApp, "app") if settings.prometheusInstrumentApp else ident)  #218 (line in Coconut source)


    return lambda app: lambda req, respond: (_coconut_where_metrics_0 if  #206 (line in Coconut source)
        _coconut_where_is_metrics_0(req) else _coconut_where_counted_1(app)  #207 (line in Coconut source)
        )(req, respond)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prometheus)  #201 (line in Coconut source)


__all__ = [  #222 (line in Coconut source)
    "PrometheusSettings",  #223 (line in Coconut source)
    "observeSeconds",  #224 (line in Coconut source)
    "instrumentHandlerValueWithHistogramAndFilter",  #225 (line in Coconut source)
    "instrumentHandlerValueWithFilter",  #226 (line in Coconut source)
    "instrumentHandlerValue",  #227 (line in Coconut source)
    "ignoreRawResponses",  #228 (line in Coconut source)
    "instrumentApp",  #229 (line in Coconut source)
    "instrumentIO",  #230 (line in Coconut source)
    "metricsApp",  #231 (line in Coconut source)
    "prometheus"]  #232 (line in Coconut source)
